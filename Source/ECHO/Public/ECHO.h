// ECHO module declaration (Unreal 5.8).
//
// The module itself is deliberately thin: it only announces itself and
// logs startup. Every system lives in its own class under Public/.

#pragma once

#include "CoreMinimal.h"
#include "Modules/ModuleManager.h"

class FEchoModule : public FDefaultGameModuleImpl
{
public:
	virtual void StartupModule() override;
	virtual void ShutdownModule() override;
};
