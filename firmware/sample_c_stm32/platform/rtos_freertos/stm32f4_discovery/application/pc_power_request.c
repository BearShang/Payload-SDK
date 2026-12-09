#include "pc_power_request.h"
#include "dji_power_management.h"

/* PC reads this record via SWD. Only the aligned command word is host-writable. */
enum {
    POWER_STARTING, POWER_READY, POWER_REQUESTING, POWER_FINISHED,
    POWER_WRONG_PORT, POWER_START_FAILED
};
static volatile struct {
    uint32_t signature;
    uint32_t command;
    uint32_t state;
    uint32_t aircraft;
    uint32_t adapter;
    uint32_t mount;
    T_DjiReturnCode result;
} s_pcPowerRequest = {0x31525750U, 0, POWER_STARTING, 0, 0, 0, 0};

static bool PcPower_CheckMount(const T_DjiAircraftInfoBaseInfo *info)
{
    s_pcPowerRequest.aircraft = info->aircraftType;
    s_pcPowerRequest.adapter = info->djiAdapterType;
    s_pcPowerRequest.mount = info->mountPosition;
    return info->aircraftType == DJI_AIRCRAFT_TYPE_M400 &&
           info->djiAdapterType == DJI_SDK_ADAPTER_TYPE_SKYPORT_V3 &&
           info->mountPosition == DJI_MOUNT_POSITION_EXTENSION_PORT_V2_NO1;
}

static T_DjiReturnCode PcPower_FixedRequestPin(E_DjiPowerManagementPinState level)
{
    /* Dec 2 board: CN1.36 is strapped low by R64. There is no MCU output on this net. */
    return level == DJI_POWER_MANAGEMENT_PIN_STATE_RESET ?
           DJI_ERROR_SYSTEM_MODULE_CODE_SUCCESS : DJI_ERROR_SYSTEM_MODULE_CODE_NONSUPPORT;
}

void PcPower_StartupFailed(T_DjiReturnCode result)
{
    s_pcPowerRequest.result = result;
    s_pcPowerRequest.state = POWER_START_FAILED;
}

void PcPower_Prepare(const T_DjiAircraftInfoBaseInfo *info)
{
    T_DjiReturnCode result;
    if (!PcPower_CheckMount(info)) {
        s_pcPowerRequest.state = POWER_WRONG_PORT;
        return;
    }
    result = DjiPowerManagement_Init();
    if (result == DJI_ERROR_SYSTEM_MODULE_CODE_SUCCESS) {
        result = DjiPowerManagement_RegWriteHighPowerApplyPinCallback(PcPower_FixedRequestPin);
    }
    if (result != DJI_ERROR_SYSTEM_MODULE_CODE_SUCCESS) {
        PcPower_StartupFailed(result);
    }
}

void PcPower_ApplicationStarted(void)
{
    if (s_pcPowerRequest.state == POWER_STARTING) {
        s_pcPowerRequest.command = 0;
        s_pcPowerRequest.state = POWER_READY;
    }
}

void PcPower_Poll(void)
{
    T_DjiAircraftInfoBaseInfo info;
    T_DjiReturnCode result;
    if (s_pcPowerRequest.state != POWER_READY || s_pcPowerRequest.command != 24U) {
        return;
    }
    s_pcPowerRequest.state = POWER_REQUESTING;
    s_pcPowerRequest.command = 0;
    result = DjiAircraftInfo_GetBaseInfo(&info);
    if (result == DJI_ERROR_SYSTEM_MODULE_CODE_SUCCESS) {
        if (!PcPower_CheckMount(&info)) {
            s_pcPowerRequest.state = POWER_WRONG_PORT;
            return;
        }
        result = DjiPowerManagement_ApplyHighPowerSyncV2(E_DJI_HIGH_POWER_VOLTAGE_24V);
    }
    s_pcPowerRequest.result = result;
    s_pcPowerRequest.state = POWER_FINISHED;
}
