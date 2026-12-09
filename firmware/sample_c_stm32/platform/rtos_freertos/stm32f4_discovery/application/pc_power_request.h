#ifndef PC_POWER_REQUEST_H
#define PC_POWER_REQUEST_H

#include "dji_aircraft_info.h"

void PcPower_Prepare(const T_DjiAircraftInfoBaseInfo *info);
void PcPower_StartupFailed(T_DjiReturnCode result);
void PcPower_ApplicationStarted(void);
void PcPower_Poll(void);

#endif
