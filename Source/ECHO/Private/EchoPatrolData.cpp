// Patrol data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_patrol_data.py
// Mirrors the Python directors: 98 patrol routes
// (patrols.py PATROLS + deepen3 / deepen4 register()).

#include "EchoPatrolData.h"

const TMap<FName, FEchoPatrolRoute>& FEchoPatrolData::GetPatrolRoutes()
{
	static TMap<FName, FEchoPatrolRoute> Routes = BuildPatrolRoutes();
	return Routes;
}

const FEchoPatrolRoute* FEchoPatrolData::FindPatrolRoute(FName RouteId)
{
	return GetPatrolRoutes().Find(RouteId);
}

TMap<FName, FEchoPatrolRoute> FEchoPatrolData::BuildPatrolRoutes()
{
	TMap<FName, FEchoPatrolRoute> Routes;
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("anchors_agent"));
		Route.Waypoints.Add(FVector(800.0f, -300.0f, 120.0f));
		Route.Waypoints.Add(FVector(1000.0f, 300.0f, 120.0f));
		Route.Waypoints.Add(FVector(800.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("anchors_boy"));
		Route.Waypoints.Add(FVector(0.0f, 100.0f, 120.0f));
		Route.Waypoints.Add(FVector(0.0f, -100.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("anchors_dad"));
		Route.Waypoints.Add(FVector(-800.0f, 100.0f, 120.0f));
		Route.Waypoints.Add(FVector(-600.0f, 400.0f, 120.0f));
		Route.Waypoints.Add(FVector(-800.0f, -100.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 70.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("anchors_garden_watch"));
		Route.Waypoints.Add(FVector(-1500.0f, -600.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1200.0f, -600.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1500.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("anchors_hallway_watch"));
		Route.Waypoints.Add(FVector(0.0f, 400.0f, 120.0f));
		Route.Waypoints.Add(FVector(-200.0f, 400.0f, 120.0f));
		Route.Waypoints.Add(FVector(-600.0f, -400.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("anchors_landlady"));
		Route.Waypoints.Add(FVector(0.0f, 400.0f, 120.0f));
		Route.Waypoints.Add(FVector(0.0f, -400.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 70.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("anchors_medic"));
		Route.Waypoints.Add(FVector(-1200.0f, -1200.0f, 120.0f));
		Route.Waypoints.Add(FVector(500.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 110.0f;
		Route.PauseSeconds = 1.5f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("anchors_regular"));
		Route.Waypoints.Add(FVector(-600.0f, 400.0f, 120.0f));
		Route.Waypoints.Add(FVector(-800.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1000.0f, 300.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 60.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("anchors_robber1"));
		Route.Waypoints.Add(FVector(-1200.0f, 100.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1200.0f, -100.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 110.0f;
		Route.PauseSeconds = 1.5f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("anchors_robber2"));
		Route.Waypoints.Add(FVector(-1200.0f, -100.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1200.0f, 100.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 110.0f;
		Route.PauseSeconds = 1.5f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("anchors_squad"));
		Route.Waypoints.Add(FVector(-600.0f, -400.0f, 120.0f));
		Route.Waypoints.Add(FVector(-600.0f, -200.0f, 120.0f));
		Route.Waypoints.Add(FVector(-800.0f, -400.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("anchors_street_cop"));
		Route.Waypoints.Add(FVector(-1500.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1800.0f, -800.0f, 120.0f));
		Route.Waypoints.Add(FVector(-2200.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("anchors_young_josh"));
		Route.Waypoints.Add(FVector(-600.0f, -200.0f, 120.0f));
		Route.Waypoints.Add(FVector(-600.0f, 200.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("convoy_escort"));
		Route.Waypoints.Add(FVector(0.0f, -1200.0f, 120.0f));
		Route.Waypoints.Add(FVector(750.0f, -1200.0f, 120.0f));
		Route.Waypoints.Add(FVector(1500.0f, -1200.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 150.0f;
		Route.PauseSeconds = 1.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("funeral_mourner"));
		Route.Waypoints.Add(FVector(600.0f, 600.0f, 0.0f));
		Route.Waypoints.Add(FVector(600.0f, 400.0f, 0.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 60.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("gala_guest1"));
		Route.Waypoints.Add(FVector(3000.0f, 1500.0f, 0.0f));
		Route.Waypoints.Add(FVector(3500.0f, 1500.0f, 0.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 70.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("gala_guest2"));
		Route.Waypoints.Add(FVector(3500.0f, -1500.0f, 0.0f));
		Route.Waypoints.Add(FVector(3000.0f, -1500.0f, 0.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 70.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("gala_press"));
		Route.Waypoints.Add(FVector(1200.0f, 1200.0f, 0.0f));
		Route.Waypoints.Add(FVector(1400.0f, 1200.0f, 0.0f));
		Route.Waypoints.Add(FVector(1200.0f, 1400.0f, 0.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("historic_h1_courtier"));
		Route.Waypoints.Add(FVector(1200.0f, -200.0f, 120.0f));
		Route.Waypoints.Add(FVector(800.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(1000.0f, 300.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 60.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("historic_h3_search"));
		Route.Waypoints.Add(FVector(-200.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(800.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 110.0f;
		Route.PauseSeconds = 1.5f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("historic_h5_guard"));
		Route.Waypoints.Add(FVector(800.0f, -300.0f, 120.0f));
		Route.Waypoints.Add(FVector(-200.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("home_driver"));
		Route.Waypoints.Add(FVector(-200.0f, 200.0f, 0.0f));
		Route.Waypoints.Add(FVector(-200.0f, 0.0f, 0.0f));
		Route.Waypoints.Add(FVector(-300.0f, 100.0f, 0.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 60.0f;
		Route.PauseSeconds = 4.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("home_robber1"));
		Route.Waypoints.Add(FVector(1200.0f, 300.0f, 0.0f));
		Route.Waypoints.Add(FVector(900.0f, 0.0f, 0.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 110.0f;
		Route.PauseSeconds = 1.5f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("home_robber2"));
		Route.Waypoints.Add(FVector(1200.0f, -300.0f, 0.0f));
		Route.Waypoints.Add(FVector(900.0f, 0.0f, 0.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 110.0f;
		Route.PauseSeconds = 1.5f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_busker"));
		Route.Waypoints.Add(FVector(1500.0f, -2000.0f, 120.0f));
		Route.Waypoints.Add(FVector(1600.0f, -1900.0f, 120.0f));
		Route.Waypoints.Add(FVector(1400.0f, -2100.0f, 120.0f));
		Route.Waypoints.Add(FVector(1500.0f, -2000.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 10.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_commander"));
		Route.Waypoints.Add(FVector(1500.0f, -2000.0f, 120.0f));
		Route.Waypoints.Add(FVector(1600.0f, -1900.0f, 120.0f));
		Route.Waypoints.Add(FVector(1400.0f, -1900.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_far_contact"));
		Route.Waypoints.Add(FVector(-2000.0f, -500.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1900.0f, -600.0f, 120.0f));
		Route.Waypoints.Add(FVector(-2100.0f, -600.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_guide"));
		Route.Waypoints.Add(FVector(2000.0f, 2500.0f, 120.0f));
		Route.Waypoints.Add(FVector(2100.0f, 2400.0f, 120.0f));
		Route.Waypoints.Add(FVector(1900.0f, 2600.0f, 120.0f));
		Route.Waypoints.Add(FVector(2000.0f, 2500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 110.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_bodega_son"));
		Route.Waypoints.Add(FVector(-1450.0f, 1100.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1500.0f, 900.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_busker"));
		Route.Waypoints.Add(FVector(1000.0f, 2500.0f, 120.0f));
		Route.Waypoints.Add(FVector(1100.0f, 2400.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_chaplain"));
		Route.Waypoints.Add(FVector(-1000.0f, -2000.0f, 120.0f));
		Route.Waypoints.Add(FVector(-900.0f, -1900.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_checkpoint_guard"));
		Route.Waypoints.Add(FVector(1600.0f, 600.0f, 120.0f));
		Route.Waypoints.Add(FVector(1500.0f, 500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_convoy_driver"));
		Route.Waypoints.Add(FVector(1500.0f, -1500.0f, 120.0f));
		Route.Waypoints.Add(FVector(1600.0f, -1400.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_curfew_mother"));
		Route.Waypoints.Add(FVector(-1200.0f, 800.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1100.0f, 900.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_far_contact"));
		Route.Waypoints.Add(FVector(-2000.0f, -500.0f, 120.0f));
		Route.Waypoints.Add(FVector(-2100.0f, -600.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_fisherman"));
		Route.Waypoints.Add(FVector(-500.0f, -2500.0f, 120.0f));
		Route.Waypoints.Add(FVector(-400.0f, -2400.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_harbor_guard"));
		Route.Waypoints.Add(FVector(-200.0f, -2500.0f, 120.0f));
		Route.Waypoints.Add(FVector(-300.0f, -2400.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_lab_driver"));
		Route.Waypoints.Add(FVector(-2200.0f, 1500.0f, 120.0f));
		Route.Waypoints.Add(FVector(-2100.0f, 1400.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_newsboy"));
		Route.Waypoints.Add(FVector(-1000.0f, 2500.0f, 120.0f));
		Route.Waypoints.Add(FVector(-900.0f, 2400.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_protester_mother"));
		Route.Waypoints.Add(FVector(2200.0f, 650.0f, 120.0f));
		Route.Waypoints.Add(FVector(2200.0f, 550.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_protester_old"));
		Route.Waypoints.Add(FVector(2150.0f, 450.0f, 120.0f));
		Route.Waypoints.Add(FVector(2150.0f, 550.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_protester_young"));
		Route.Waypoints.Add(FVector(2250.0f, 550.0f, 120.0f));
		Route.Waypoints.Add(FVector(2200.0f, 650.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_south_kid"));
		Route.Waypoints.Add(FVector(1000.0f, -1500.0f, 120.0f));
		Route.Waypoints.Add(FVector(1100.0f, -1400.0f, 120.0f));
		Route.Waypoints.Add(FVector(900.0f, -1600.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_squad_patrol"));
		Route.Waypoints.Add(FVector(2000.0f, 2000.0f, 120.0f));
		Route.Waypoints.Add(FVector(2100.0f, 2100.0f, 120.0f));
		Route.Waypoints.Add(FVector(1900.0f, 1900.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_stray_dog"));
		Route.Waypoints.Add(FVector(500.0f, 1000.0f, 120.0f));
		Route.Waypoints.Add(FVector(600.0f, 1100.0f, 120.0f));
		Route.Waypoints.Add(FVector(400.0f, 900.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_tired_guard"));
		Route.Waypoints.Add(FVector(2000.0f, 2500.0f, 120.0f));
		Route.Waypoints.Add(FVector(2100.0f, 2500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_triage_medic"));
		Route.Waypoints.Add(FVector(1800.0f, -1000.0f, 120.0f));
		Route.Waypoints.Add(FVector(1700.0f, -1100.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_hl_vendor"));
		Route.Waypoints.Add(FVector(-1500.0f, 1300.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1400.0f, 1400.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_printer"));
		Route.Waypoints.Add(FVector(-2100.0f, -600.0f, 120.0f));
		Route.Waypoints.Add(FVector(-2000.0f, -600.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 60.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_protester1"));
		Route.Waypoints.Add(FVector(2150.0f, 450.0f, 120.0f));
		Route.Waypoints.Add(FVector(2250.0f, 550.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 70.0f;
		Route.PauseSeconds = 1.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_protester2"));
		Route.Waypoints.Add(FVector(2250.0f, 550.0f, 120.0f));
		Route.Waypoints.Add(FVector(2200.0f, 650.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 70.0f;
		Route.PauseSeconds = 1.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_protester3"));
		Route.Waypoints.Add(FVector(2200.0f, 650.0f, 120.0f));
		Route.Waypoints.Add(FVector(2150.0f, 450.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 70.0f;
		Route.PauseSeconds = 1.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_tip_caller"));
		Route.Waypoints.Add(FVector(-1000.0f, 2500.0f, 120.0f));
		Route.Waypoints.Add(FVector(-900.0f, 2400.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1100.0f, 2600.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1000.0f, 2500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 110.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_vendor"));
		Route.Waypoints.Add(FVector(-1500.0f, 900.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1400.0f, 800.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1600.0f, 1000.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1500.0f, 900.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 6.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("hub_wall_patrol"));
		Route.Waypoints.Add(FVector(2500.0f, -300.0f, 120.0f));
		Route.Waypoints.Add(FVector(2500.0f, 300.0f, 120.0f));
		Route.Waypoints.Add(FVector(1500.0f, 500.0f, 120.0f));
		Route.Waypoints.Add(FVector(1500.0f, -300.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 120.0f;
		Route.PauseSeconds = 1.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("j16_spider_guard"));
		Route.Waypoints.Add(FVector(500.0f, -200.0f, 120.0f));
		Route.Waypoints.Add(FVector(0.0f, -500.0f, 120.0f));
		Route.Waypoints.Add(FVector(500.0f, 500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("j9b_market_patrol"));
		Route.Waypoints.Add(FVector(-1000.0f, 1000.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1000.0f, 1200.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("josh_ava"));
		Route.Waypoints.Add(FVector(1500.0f, 1600.0f, 120.0f));
		Route.Waypoints.Add(FVector(1500.0f, 1500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("josh_charlie"));
		Route.Waypoints.Add(FVector(1600.0f, 1400.0f, 120.0f));
		Route.Waypoints.Add(FVector(1500.0f, 1500.0f, 120.0f));
		Route.Waypoints.Add(FVector(1400.0f, 1400.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("josh_dylan"));
		Route.Waypoints.Add(FVector(1400.0f, 1400.0f, 120.0f));
		Route.Waypoints.Add(FVector(1500.0f, 1500.0f, 120.0f));
		Route.Waypoints.Add(FVector(1600.0f, 1400.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("josh_far_leader"));
		Route.Waypoints.Add(FVector(0.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(500.0f, 500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("josh_guard_campus"));
		Route.Waypoints.Add(FVector(-1000.0f, 500.0f, 120.0f));
		Route.Waypoints.Add(FVector(0.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(1000.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 120.0f;
		Route.PauseSeconds = 1.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("josh_squad_riverside"));
		Route.Waypoints.Add(FVector(0.0f, -2000.0f, 120.0f));
		Route.Waypoints.Add(FVector(500.0f, -2000.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 120.0f;
		Route.PauseSeconds = 1.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("killers_robber1"));
		Route.Waypoints.Add(FVector(1700.0f, 300.0f, 0.0f));
		Route.Waypoints.Add(FVector(1600.0f, 0.0f, 0.0f));
		Route.Waypoints.Add(FVector(1700.0f, -300.0f, 0.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("killers_robber2"));
		Route.Waypoints.Add(FVector(1700.0f, -300.0f, 0.0f));
		Route.Waypoints.Add(FVector(1600.0f, 0.0f, 0.0f));
		Route.Waypoints.Add(FVector(1700.0f, 300.0f, 0.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("lab_assistant"));
		Route.Waypoints.Add(FVector(800.0f, 900.0f, 0.0f));
		Route.Waypoints.Add(FVector(500.0f, 900.0f, 0.0f));
		Route.Waypoints.Add(FVector(800.0f, 700.0f, 0.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("lab_crew_owen"));
		Route.Waypoints.Add(FVector(800.0f, 900.0f, 0.0f));
		Route.Waypoints.Add(FVector(500.0f, 900.0f, 0.0f));
		Route.Waypoints.Add(FVector(800.0f, 1100.0f, 0.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("lab_crew_priya"));
		Route.Waypoints.Add(FVector(800.0f, 900.0f, 0.0f));
		Route.Waypoints.Add(FVector(500.0f, 900.0f, 0.0f));
		Route.Waypoints.Add(FVector(800.0f, 700.0f, 0.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("rivers_aide"));
		Route.Waypoints.Add(FVector(-600.0f, 100.0f, 120.0f));
		Route.Waypoints.Add(FVector(-400.0f, 300.0f, 120.0f));
		Route.Waypoints.Add(FVector(-800.0f, 300.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 70.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("rivers_assistant"));
		Route.Waypoints.Add(FVector(1700.0f, 300.0f, 120.0f));
		Route.Waypoints.Add(FVector(1700.0f, -300.0f, 120.0f));
		Route.Waypoints.Add(FVector(1900.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("rivers_guard"));
		Route.Waypoints.Add(FVector(-1700.0f, -400.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1700.0f, 400.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1900.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("squad_chicago"));
		Route.Waypoints.Add(FVector(2300.0f, -2500.0f, 120.0f));
		Route.Waypoints.Add(FVector(2500.0f, -2500.0f, 120.0f));
		Route.Waypoints.Add(FVector(2700.0f, -2500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("squad_robbery"));
		Route.Waypoints.Add(FVector(-2700.0f, -1500.0f, 120.0f));
		Route.Waypoints.Add(FVector(-2500.0f, -1500.0f, 120.0f));
		Route.Waypoints.Add(FVector(-2300.0f, -1500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 110.0f;
		Route.PauseSeconds = 1.5f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("t1_officer"));
		Route.Waypoints.Add(FVector(-900.0f, -620.0f, 15.0f));
		Route.Waypoints.Add(FVector(-1150.0f, 640.0f, 15.0f));
		Route.Waypoints.Add(FVector(-900.0f, 640.0f, 15.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("t1_owner"));
		Route.Waypoints.Add(FVector(1065.0f, 1000.0f, 15.0f));
		Route.Waypoints.Add(FVector(980.0f, 760.0f, 15.0f));
		Route.Waypoints.Add(FVector(1100.0f, 900.0f, 15.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 70.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("t1_son"));
		Route.Waypoints.Add(FVector(1090.0f, 905.0f, 15.0f));
		Route.Waypoints.Add(FVector(1100.0f, 900.0f, 15.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("t2_arsonist"));
		Route.Waypoints.Add(FVector(-1500.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1500.0f, 500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("t3_corridor_guard"));
		Route.Waypoints.Add(FVector(1000.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(1000.0f, 500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("t4_watchman"));
		Route.Waypoints.Add(FVector(1500.0f, 500.0f, 120.0f));
		Route.Waypoints.Add(FVector(1500.0f, -500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 3.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("t5_chambers_clerk"));
		Route.Waypoints.Add(FVector(1000.0f, -1000.0f, 120.0f));
		Route.Waypoints.Add(FVector(1250.0f, -1000.0f, 120.0f));
		Route.Waypoints.Add(FVector(1000.0f, -750.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("t7_aide"));
		Route.Waypoints.Add(FVector(0.0f, 500.0f, 120.0f));
		Route.Waypoints.Add(FVector(250.0f, 500.0f, 120.0f));
		Route.Waypoints.Add(FVector(0.0f, 750.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_aide"));
		Route.Waypoints.Add(FVector(0.0f, 500.0f, 120.0f));
		Route.Waypoints.Add(FVector(500.0f, 500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 1.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_alley_watch"));
		Route.Waypoints.Add(FVector(0.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(500.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_assistant"));
		Route.Waypoints.Add(FVector(-1500.0f, -1000.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1500.0f, -500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_court_steps"));
		Route.Waypoints.Add(FVector(-1000.0f, 500.0f, 120.0f));
		Route.Waypoints.Add(FVector(-500.0f, 500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_garage_guard"));
		Route.Waypoints.Add(FVector(1500.0f, -1000.0f, 120.0f));
		Route.Waypoints.Add(FVector(1000.0f, -1000.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_garage_watch"));
		Route.Waypoints.Add(FVector(-500.0f, -1000.0f, 120.0f));
		Route.Waypoints.Add(FVector(0.0f, -1000.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::PingPong;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_john"));
		Route.Waypoints.Add(FVector(-1900.0f, -100.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1800.0f, -200.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1900.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_plaza_guard"));
		Route.Waypoints.Add(FVector(-1500.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1000.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1500.0f, 500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 1.5f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_plaza_night"));
		Route.Waypoints.Add(FVector(2000.0f, 1000.0f, 120.0f));
		Route.Waypoints.Add(FVector(2000.0f, 500.0f, 120.0f));
		Route.Waypoints.Add(FVector(1500.0f, 1000.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_plaza_tail"));
		Route.Waypoints.Add(FVector(1500.0f, 1000.0f, 120.0f));
		Route.Waypoints.Add(FVector(500.0f, 1000.0f, 120.0f));
		Route.Waypoints.Add(FVector(1500.0f, 500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 110.0f;
		Route.PauseSeconds = 1.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_roof_watch"));
		Route.Waypoints.Add(FVector(-500.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(-500.0f, 500.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1000.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_rooftop_watch"));
		Route.Waypoints.Add(FVector(-500.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(0.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(500.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_saved_block"));
		Route.Waypoints.Add(FVector(1500.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(1000.0f, 0.0f, 120.0f));
		Route.Waypoints.Add(FVector(1500.0f, 500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 80.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_site_night"));
		Route.Waypoints.Add(FVector(0.0f, -1000.0f, 120.0f));
		Route.Waypoints.Add(FVector(0.0f, -500.0f, 120.0f));
		Route.Waypoints.Add(FVector(500.0f, -1000.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_street_watch"));
		Route.Waypoints.Add(FVector(500.0f, 500.0f, 120.0f));
		Route.Waypoints.Add(FVector(0.0f, 500.0f, 120.0f));
		Route.Waypoints.Add(FVector(1000.0f, 500.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 100.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_tenement_roof"));
		Route.Waypoints.Add(FVector(1500.0f, 500.0f, 120.0f));
		Route.Waypoints.Add(FVector(1000.0f, 500.0f, 120.0f));
		Route.Waypoints.Add(FVector(1500.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 85.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	{
		FEchoPatrolRoute Route;
		Route.RouteId = FName(TEXT("trials_tyler"));
		Route.Waypoints.Add(FVector(-1900.0f, 100.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1800.0f, 200.0f, 120.0f));
		Route.Waypoints.Add(FVector(-1900.0f, 0.0f, 120.0f));
		Route.Mode = EEchoPatrolMode::Loop;
		Route.Speed = 90.0f;
		Route.PauseSeconds = 2.0f;
		Routes.Add(Route.RouteId, Route);
	}
	return Routes;
}
