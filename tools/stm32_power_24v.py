"""Inspect or manually trigger the M400 / SkyPort V3 / E1 payload power request."""

import argparse
import re
import sys
import time
from pathlib import Path
from typing import NamedTuple

from elftools.elf.elffile import ELFFile
from pyocd.core.exceptions import Error as ProbeError
from pyocd.core.helpers import ConnectHelper
from pyocd.core.target import Target


PROJECT = (Path(__file__).resolve().parents[1] / "firmware/sample_c_stm32/platform"
           / "rtos_freertos/stm32f4_discovery/project/mdk")
READY, REQUESTING, FINISHED = 1, 2, 3
STATES = ("初始化中", "可手动申请", "申请中", "本次申请已结束", "挂载口不匹配", "初始化失败")


class PowerStatus(NamedTuple):
    command: int
    state: int
    aircraft: int
    adapter: int
    mount: int
    result: int


def firmware_layout():
    with (PROJECT / "Objects/mdk_app.axf").open("rb") as stream:
        image, = [p for p in ELFFile(stream).iter_segments() if p["p_type"] == "PT_LOAD" and p["p_filesz"]]
        start, data = image["p_paddr"], image.data()
    link_map = (PROJECT / "build/mdk_app.map").read_text(errors="replace")
    match = re.search(r"^\s*s_pcPowerRequest\s+(0x\w+)\s+Data\s+32\s+pc_power_request\.o", link_map, re.M)
    if not match or start != 0x08010000:
        raise ValueError("当前 AXF 或 MAP 与手动申请固件不匹配。")
    mailbox = int(match[1], 16)
    if mailbox % 8 or not 0x20000000 <= mailbox <= 0x20020000 - 32:
        raise ValueError("MAP 中的状态记录地址无效。")
    return start, data, mailbox


def read_status(core, addr):
    if core.get_state() != Target.State.RUNNING or core.read32(0xE000ED08) != 0x08010000:
        raise RuntimeError("STM32 应用未运行。")
    magic, command, state, aircraft, adapter, mount, low, high = core.read_memory_block32(addr, 8)
    if magic != 0x31525750 or state >= len(STATES):
        raise RuntimeError("板上状态记录与本地 MAP 不匹配。")
    return PowerStatus(command, state, aircraft, adapter, mount, (high << 32) | low)


def show(status):
    print(f"{STATES[status.state]}  aircraft={status.aircraft}  adapter={status.adapter}  "
          f"mount={status.mount}  SDK=0x{status.result:016X}")


def run(core, layout, request):
    start, data, addr = layout
    # Check every loaded byte before using a RAM address from the local link map.
    for offset in range(0, len(data), 4096):
        chunk = data[offset:offset + 4096]
        if bytes(core.read_memory_block8(start + offset, len(chunk))) != chunk:
            raise RuntimeError("板上固件与本地 AXF 不一致，未写入请求。")
    status = read_status(core, addr)
    show(status)
    if not request:
        return
    if (status.state, status.command, status.aircraft, status.adapter, status.mount) != (READY, 0, 103, 4, 1):
        raise RuntimeError("仅在 M400 / SkyPort V3 / E1 就绪时接受一次申请。")
    if not sys.stdin.isatty():
        raise RuntimeError("请在交互终端手动确认。")
    if input("按回车申请一次 24 V，输入其他内容取消："):
        print("已取消。")
        return
    if read_status(core, addr) != status:
        raise RuntimeError("设备状态已改变，未写入请求。")
    core.write32(addr + 4, 24)
    core.flush()
    deadline = time.monotonic() + 8
    while time.monotonic() < deadline:
        status = read_status(core, addr)
        if status.state == FINISHED and status.result == 0:
            show(status)
            print("SDK 请求成功。请用万用表测 VCC 对 GND。")
            return
        if status.state not in (READY, REQUESTING):
            show(status)
            raise RuntimeError("申请未成功。")
        time.sleep(0.1)
    raise RuntimeError("等待结果超时，结果未知。可用无参数模式查询状态。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", action="store_true", help="等待人工回车后申请一次，默认仅查询")
    args = parser.parse_args()
    layout = firmware_layout()
    probes = ConnectHelper.get_all_connected_probes(blocking=False)
    if len(probes) != 1 or "CMSIS-DAP" not in probes[0].description:
        raise RuntimeError("需要连接一只 CMSIS-DAP 调试器。")
    options = dict(target_override="cortex_m", connect_mode="attach", auto_unlock=False,
                   resume_on_disconnect=False, no_config=True, frequency=1000000)
    session = ConnectHelper.session_with_chosen_probe(blocking=False, unique_id=probes[0].unique_id, options=options)
    if session is None:
        raise RuntimeError("调试器已断开。")
    with session:
        run(session.target.selected_core, layout, args.request)


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, ValueError, OSError, ProbeError, EOFError) as error:
        sys.exit(str(error))
