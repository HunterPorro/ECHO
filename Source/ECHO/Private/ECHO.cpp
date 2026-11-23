// ECHO module implementation (Unreal 5.8).

#include "ECHO.h"

IMPLEMENT_MODULE(FEchoModule, ECHO)

void FEchoModule::StartupModule()
{
	UE_LOG(LogTemp, Log, TEXT("ECHO module starting up."));
}

void FEchoModule::ShutdownModule()
{
	UE_LOG(LogTemp, Log, TEXT("ECHO module shutting down."));
}
