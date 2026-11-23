// Collectibles data for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_collectibles_data.py
// Mirrors the Python directors: 273 collectibles (87 Echoes, 10 Ledger pages, 88 journals / notes, 6 field notes, 82 conversations)
// (collectibles.py + hub_life.py + systems_deep.py).

#include "EchoCollectiblesData.h"

const TMap<FName, FEchoCollectibleSpec>& FEchoCollectiblesData::GetCollectibles()
{
	static TMap<FName, FEchoCollectibleSpec> Collectibles = BuildCollectibles();
	return Collectibles;
}

const TArray<FName>& FEchoCollectiblesData::GetCollectibleOrder()
{
	static const TArray<FName> Order = {
		FName(TEXT("echo_bodega_menu")),
		FName(TEXT("echo_counter_bell")),
		FName(TEXT("echo_house_key")),
		FName(TEXT("echo_garden_rose")),
		FName(TEXT("echo_train_ticket")),
		FName(TEXT("echo_raid_glove")),
		FName(TEXT("echo_school_note")),
		FName(TEXT("echo_bodega_sign")),
		FName(TEXT("echo_far_band")),
		FName(TEXT("echo_miami_ticket")),
		FName(TEXT("echo_library_card")),
		FName(TEXT("echo_aviator")),
		FName(TEXT("hl_echo_menu_2010")),
		FName(TEXT("hl_echo_tram_ticket")),
		FName(TEXT("hl_echo_poster_unprinted")),
		FName(TEXT("hl_echo_photo_wall")),
		FName(TEXT("hl_echo_bike")),
		FName(TEXT("echo_hb2_gala_ticket")),
		FName(TEXT("echo_hb2_ferry_coin")),
		FName(TEXT("echo_hb2_press_plate")),
		FName(TEXT("echo_hb2_library_book")),
		FName(TEXT("echo_gold_banner")),
		FName(TEXT("echo_market_coin")),
		FName(TEXT("echo_bridge_lamp")),
		FName(TEXT("echo_shop_candle")),
		FName(TEXT("echo_hub4_lily")),
		FName(TEXT("echo_hub4_photo")),
		FName(TEXT("echo_hub4_bandage")),
		FName(TEXT("echo_hub4_key")),
		FName(TEXT("echo_hub5_letter")),
		FName(TEXT("echo_hub5_thimble")),
		FName(TEXT("echo_hub5_lens")),
		FName(TEXT("echo_hub5_honey")),
		FName(TEXT("echo_hub6_ledger")),
		FName(TEXT("echo_hub6_key")),
		FName(TEXT("echo_hub6_manifest")),
		FName(TEXT("echo_hub6_logbook")),
		FName(TEXT("echo_bodega_receipt")),
		FName(TEXT("echo_isabella_earring")),
		FName(TEXT("echo_chicago_ticket_stub")),
		FName(TEXT("echo_luoyang_inkstone")),
		FName(TEXT("echo_kyoto_lantern")),
		FName(TEXT("echo_syracuse_lever")),
		FName(TEXT("echo_paper_sheet")),
		FName(TEXT("echo_pazzi_dagger")),
		FName(TEXT("echo_ryoma_letter")),
		FName(TEXT("echo_reed_plan")),
		FName(TEXT("echo_sand_circle")),
		FName(TEXT("echo_hypatia_scroll")),
		FName(TEXT("echo_leonardo_sketch")),
		FName(TEXT("echo_ada_notes")),
		FName(TEXT("echo_curie_notebook")),
		FName(TEXT("echo_turing_paper")),
		FName(TEXT("echo_gutenberg_page")),
		FName(TEXT("echo_galileo_dialogue")),
		FName(TEXT("echo_nightingale_rose")),
		FName(TEXT("echo_parks_transfer")),
		FName(TEXT("echo_johnson_sheet")),
		FName(TEXT("echo_kepler_ellipse")),
		FName(TEXT("echo_anning_fossil")),
		FName(TEXT("echo_darwin_finch")),
		FName(TEXT("echo_newton_prism")),
		FName(TEXT("echo_tubman_lantern")),
		FName(TEXT("echo_copernicus_book")),
		FName(TEXT("echo_mendel_peas")),
		FName(TEXT("echo_pasteur_vial")),
		FName(TEXT("echo_goodall_grass")),
		FName(TEXT("echo_carson_feather")),
		FName(TEXT("echo_euclid_scroll")),
		FName(TEXT("echo_pythagoras_tablet")),
		FName(TEXT("echo_fleming_plate")),
		FName(TEXT("echo_salk_vial")),
		FName(TEXT("echo_franklin_photo")),
		FName(TEXT("echo_bell_receiver")),
		FName(TEXT("echo_edison_bulb")),
		FName(TEXT("echo_wright_flyer")),
		FName(TEXT("echo_earhart_vega")),
		FName(TEXT("echo_armstrong_boot")),
		FName(TEXT("echo_tesla_patent")),
		FName(TEXT("echo_babbage_plan")),
		FName(TEXT("echo_hopper_tape")),
		FName(TEXT("echo_braille_book")),
		FName(TEXT("echo_ride_checklist")),
		FName(TEXT("echo_deli_receipt")),
		FName(TEXT("echo_dance_ticket")),
		FName(TEXT("echo_radio_dial")),
		FName(TEXT("echo_blue_tile")),
		FName(TEXT("S0")),
		FName(TEXT("S1")),
		FName(TEXT("S1a")),
		FName(TEXT("S1b")),
		FName(TEXT("S2")),
		FName(TEXT("S2a")),
		FName(TEXT("S3")),
		FName(TEXT("S3a")),
		FName(TEXT("S4")),
		FName(TEXT("S5")),
		FName(TEXT("rivers_journal_1")),
		FName(TEXT("rivers_journal_2")),
		FName(TEXT("rivers_journal_3")),
		FName(TEXT("rivers_journal_4")),
		FName(TEXT("rivers_journal_5")),
		FName(TEXT("rivers_journal_6")),
		FName(TEXT("rivers_journal_7")),
		FName(TEXT("rivers_journal_8")),
		FName(TEXT("hl_journal_bodega")),
		FName(TEXT("hl_journal_wall")),
		FName(TEXT("hl_journal_dog")),
		FName(TEXT("hb2_journal_ferry")),
		FName(TEXT("hb2_journal_shelter")),
		FName(TEXT("hb2_journal_window")),
		FName(TEXT("hb2_journal_library")),
		FName(TEXT("hub3_note_sign")),
		FName(TEXT("hub3_note_market")),
		FName(TEXT("hub3_note_bridge")),
		FName(TEXT("hub3_note_archive")),
		FName(TEXT("journal_hub4_lily")),
		FName(TEXT("journal_hub4_photo")),
		FName(TEXT("journal_hub4_bandage")),
		FName(TEXT("journal_hub4_key")),
		FName(TEXT("journal_hub5_letter")),
		FName(TEXT("journal_hub5_thimble")),
		FName(TEXT("journal_hub5_lens")),
		FName(TEXT("journal_hub5_honey")),
		FName(TEXT("journal_hub6_ledger")),
		FName(TEXT("journal_hub6_key")),
		FName(TEXT("journal_hub6_manifest")),
		FName(TEXT("journal_hub6_logbook")),
		FName(TEXT("journal_josh6_captain")),
		FName(TEXT("journal_josh6_clock")),
		FName(TEXT("journal_josh6_bell")),
		FName(TEXT("journal_josh6_edison")),
		FName(TEXT("journal_josh6_wright")),
		FName(TEXT("journal_josh6_ledger")),
		FName(TEXT("journal_josh6_earhart")),
		FName(TEXT("journal_josh6_armstrong")),
		FName(TEXT("journal_josh6_scrip")),
		FName(TEXT("journal_josh6_type")),
		FName(TEXT("journal_josh6_ice")),
		FName(TEXT("journal_josh6_lamp")),
		FName(TEXT("detail4_journal_1")),
		FName(TEXT("detail4_journal_2")),
		FName(TEXT("anchor_note_a2")),
		FName(TEXT("anchor_note_a3")),
		FName(TEXT("anchor_note_a4")),
		FName(TEXT("historic_note_1")),
		FName(TEXT("historic_note_2")),
		FName(TEXT("historic_note_3")),
		FName(TEXT("historic_note_4")),
		FName(TEXT("historic_note_5")),
		FName(TEXT("historic_note_6")),
		FName(TEXT("historic_note_7")),
		FName(TEXT("historic_note_8")),
		FName(TEXT("historic_note_9")),
		FName(TEXT("historic_note_10")),
		FName(TEXT("historic_note_11")),
		FName(TEXT("historic_note_12")),
		FName(TEXT("historic_note_13")),
		FName(TEXT("historic_note_14")),
		FName(TEXT("historic_note_15")),
		FName(TEXT("historic_note_16")),
		FName(TEXT("historic_note_17")),
		FName(TEXT("historic_note_18")),
		FName(TEXT("historic_note_19")),
		FName(TEXT("historic_note_20")),
		FName(TEXT("historic_note_21")),
		FName(TEXT("historic_note_22")),
		FName(TEXT("historic_note_23")),
		FName(TEXT("historic_note_24")),
		FName(TEXT("historic_note_25")),
		FName(TEXT("historic_note_26")),
		FName(TEXT("historic_note_27")),
		FName(TEXT("historic_note_28")),
		FName(TEXT("historic_note_29")),
		FName(TEXT("historic_note_30")),
		FName(TEXT("historic_note_31")),
		FName(TEXT("historic_note_32")),
		FName(TEXT("historic_note_33")),
		FName(TEXT("historic_note_34")),
		FName(TEXT("historic_note_35")),
		FName(TEXT("historic_note_36")),
		FName(TEXT("historic_note_37")),
		FName(TEXT("historic_note_38")),
		FName(TEXT("historic_note_39")),
		FName(TEXT("historic_note_40")),
		FName(TEXT("fieldnote_market")),
		FName(TEXT("fieldnote_holdout")),
		FName(TEXT("fieldnote_hall")),
		FName(TEXT("fieldnote_spider")),
		FName(TEXT("fieldnote_smoke")),
		FName(TEXT("fieldnote_alley")),
		FName(TEXT("dylan_bodega")),
		FName(TEXT("dylan_sewers")),
		FName(TEXT("dylan_miami")),
		FName(TEXT("charlie_wall")),
		FName(TEXT("charlie_far")),
		FName(TEXT("charlie_campus")),
		FName(TEXT("ava_riverside")),
		FName(TEXT("ava_far")),
		FName(TEXT("ava_miami")),
		FName(TEXT("far_intro")),
		FName(TEXT("far_bridge")),
		FName(TEXT("far_final")),
		FName(TEXT("hl_conv_dylan_seam")),
		FName(TEXT("hl_conv_dylan_fracture")),
		FName(TEXT("hl_conv_dylan_safehouse")),
		FName(TEXT("hl_conv_charlie_protest")),
		FName(TEXT("hl_conv_charlie_checkpoint")),
		FName(TEXT("hl_conv_charlie_south")),
		FName(TEXT("hl_conv_ava_bodega")),
		FName(TEXT("hl_conv_ava_harbor")),
		FName(TEXT("hl_conv_ava_wall")),
		FName(TEXT("hl_conv_far_basement")),
		FName(TEXT("hl_conv_far_roof")),
		FName(TEXT("hl_conv_far_restored")),
		FName(TEXT("dylan_paper")),
		FName(TEXT("charlie_medici")),
		FName(TEXT("ava_ryoma")),
		FName(TEXT("far_imhotep")),
		FName(TEXT("dylan_archimedes")),
		FName(TEXT("charlie_bodega_key")),
		FName(TEXT("d4_deli_sign")),
		FName(TEXT("d4_payphone")),
		FName(TEXT("d4_far_poster")),
		FName(TEXT("d4_sewer_arrow")),
		FName(TEXT("d4_radio_far")),
		FName(TEXT("d4_dance_poster")),
		FName(TEXT("d4_library_books")),
		FName(TEXT("d4_park_regrowth")),
		FName(TEXT("hb2_conv_dylan_ferry")),
		FName(TEXT("hb2_conv_charlie_press")),
		FName(TEXT("hb2_conv_ava_window")),
		FName(TEXT("hb2_conv_far_library")),
		FName(TEXT("hub3_talk_painter")),
		FName(TEXT("hub3_talk_stallholder")),
		FName(TEXT("hub3_talk_keeper")),
		FName(TEXT("hub3_talk_archivist")),
		FName(TEXT("conv_hub4_florist")),
		FName(TEXT("conv_hub4_photographer")),
		FName(TEXT("conv_hub4_doctor")),
		FName(TEXT("conv_hub4_clockmaker")),
		FName(TEXT("conv_hub5_postman")),
		FName(TEXT("conv_hub5_seamstress")),
		FName(TEXT("conv_hub5_lighthouse")),
		FName(TEXT("conv_hub5_beekeeper")),
		FName(TEXT("conv_hub6_undertaker")),
		FName(TEXT("conv_hub6_clockmaker")),
		FName(TEXT("conv_hub6_captain")),
		FName(TEXT("conv_hub6_daughter")),
		FName(TEXT("josh2_conv_ava_sewers")),
		FName(TEXT("josh2_conv_charlie_roof")),
		FName(TEXT("josh2_conv_dylan_smoke")),
		FName(TEXT("josh2_conv_far_leader")),
		FName(TEXT("josh2_conv_charlie_elevator")),
		FName(TEXT("josh2_conv_dylan_lab")),
		FName(TEXT("josh3_conv_dylan_corner")),
		FName(TEXT("josh3_conv_charlie_market")),
		FName(TEXT("josh3_conv_dylan_warehouse")),
		FName(TEXT("josh3_conv_ava_rig")),
		FName(TEXT("josh3_conv_charlie_stairs")),
		FName(TEXT("josh3_conv_dylan_miami")),
		FName(TEXT("josh4_conv_ava_survivor")),
		FName(TEXT("josh4_conv_dylan_letter")),
		FName(TEXT("josh4_conv_ava_jump")),
		FName(TEXT("josh4_conv_charlie_door")),
		FName(TEXT("josh4_conv_dylan_school")),
		FName(TEXT("josh4_conv_ava_home")),
		FName(TEXT("josh5_conv_ava_neighbour")),
		FName(TEXT("josh5_conv_dylan_radio")),
		FName(TEXT("josh5_conv_charlie_weakspot")),
		FName(TEXT("josh5_conv_dylan_manhole")),
		FName(TEXT("josh5_conv_dylan_date")),
		FName(TEXT("josh5_conv_charlie_miami")),
	};
	return Order;
}

const FEchoCollectibleSpec* FEchoCollectiblesData::FindCollectible(FName CollectibleId)
{
	return GetCollectibles().Find(CollectibleId);
}

TMap<FName, FEchoCollectibleSpec> FEchoCollectiblesData::BuildCollectibles()
{
	TMap<FName, FEchoCollectibleSpec> Collectibles;
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_bodega_menu"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A menu from the bodega, 2010"));
		Spec.Text = FString(TEXT("A laminated menu. The prices are in pencil. Your dad's handwriting."));
		Spec.FoundFlag = FName(TEXT("echo_echo_bodega_menu"));
		Spec.Map = FName(TEXT("L_Anchor_Bodega2010"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_counter_bell"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("The counter bell"));
		Spec.Text = FString(TEXT("The bell your dad rang when a regular came in. It rings in no timeline now."));
		Spec.FoundFlag = FName(TEXT("echo_echo_counter_bell"));
		Spec.Map = FName(TEXT("L_Anchor_Bodega2010"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_house_key"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A house key, still warm"));
		Spec.Text = FString(TEXT("Isabella's key. Warm, as if someone just held it. No one has, in years."));
		Spec.FoundFlag = FName(TEXT("echo_echo_house_key"));
		Spec.Map = FName(TEXT("L_Anchor_RobberyNight"));
		Spec.VisibleStates.Add(FName(TEXT("S0")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_garden_rose"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A rose, cut that morning"));
		Spec.Text = FString(TEXT("A rose from the garden, cut the morning of the night. It has not wilted."));
		Spec.FoundFlag = FName(TEXT("echo_echo_garden_rose"));
		Spec.Map = FName(TEXT("L_Anchor_RobberyNight"));
		Spec.VisibleStates.Add(FName(TEXT("S0")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_train_ticket"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A train ticket, Chicago 1907"));
		Spec.Text = FString(TEXT("A third-class ticket, Chicago to Lakemont. One way. The name is smudged out."));
		Spec.FoundFlag = FName(TEXT("echo_echo_train_ticket"));
		Spec.Map = FName(TEXT("L_Anchor_Chicago1900s"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_raid_glove"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A black glove, left behind"));
		Spec.Text = FString(TEXT("A Death Squad glove, dropped in the raid. The squad never leaves things behind \u2014 except here."));
		Spec.FoundFlag = FName(TEXT("echo_echo_raid_glove"));
		Spec.Map = FName(TEXT("L_Anchor_Chicago1900s"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_school_note"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A note, passed in class"));
		Spec.Text = FString(TEXT("A folded note in Ava's handwriting: 'meet me after school'. The school is a ruin now."));
		Spec.FoundFlag = FName(TEXT("echo_echo_school_note"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.VisibleStates.Add(FName(TEXT("S2a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_bodega_sign"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("The Lucky Star sign, unbroken"));
		Spec.Text = FString(TEXT("The bodega sign, whole and lit. In this state the shop is rubble \u2014 the sign remembers."));
		Spec.FoundFlag = FName(TEXT("echo_echo_bodega_sign"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_far_band"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A FAR armband, clean"));
		Spec.Text = FString(TEXT("A red armband, clean and new. The one Dylan wore the day he joined."));
		Spec.FoundFlag = FName(TEXT("echo_echo_far_band"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.VisibleStates.Add(FName(TEXT("S3a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_miami_ticket"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A bus ticket, Miami 1989"));
		Spec.Text = FString(TEXT("A bus ticket to Miami High, January 1989. The date is the day everything reset."));
		Spec.FoundFlag = FName(TEXT("echo_echo_miami_ticket"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_library_card"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A library card, young Rivers"));
		Spec.Text = FString(TEXT("A library card in a young man's handwriting. The name is Rivers. He has not met her yet."));
		Spec.FoundFlag = FName(TEXT("echo_echo_library_card"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_aviator"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("Aviator sunglasses, 1989"));
		Spec.Text = FString(TEXT("Aviators, left on a bench outside the school. Somebody's whole summer, in one object."));
		Spec.FoundFlag = FName(TEXT("echo_echo_aviator"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_echo_menu_2010"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A menu from the Lucky Star, 2010"));
		Spec.Text = FString(TEXT("A laminated menu, prices in pencil. In this timeline the shop never reopened \u2014 the menu remembers when it was alive."));
		Spec.FoundFlag = FName(TEXT("echo_hl_echo_menu_2010"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S0")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_echo_tram_ticket"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A tram ticket, the Elevated that never was"));
		Spec.Text = FString(TEXT("A ticket for a line that was never built. The paper is real. The line is not."));
		Spec.FoundFlag = FName(TEXT("echo_hl_echo_tram_ticket"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S2a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_echo_poster_unprinted"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A protest poster, never printed"));
		Spec.Text = FString(TEXT("A poster for a march that never happened, in a city that forgot how to march."));
		Spec.FoundFlag = FName(TEXT("echo_hl_echo_poster_unprinted"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S4")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_echo_photo_wall"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A photograph: the wall, not yet built"));
		Spec.Text = FString(TEXT("A photograph of this plaza with no wall in it. Somebody kept it. Somebody remembers."));
		Spec.FoundFlag = FName(TEXT("echo_hl_echo_photo_wall"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_echo_bike"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A child's bike, rusted"));
		Spec.Text = FString(TEXT("A small bike, rusted, left against a ruined wall. Nobody came back for it."));
		Spec.FoundFlag = FName(TEXT("echo_hl_echo_bike"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hb2_gala_ticket"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A gala ticket, unused"));
		Spec.Text = FString(TEXT("A gala ticket, unused. Somebody bought a seat and never sat in it."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hb2_gala_ticket"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S0")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hb2_ferry_coin"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A ferry coin, worn smooth"));
		Spec.Text = FString(TEXT("A ferry coin, worn smooth by a thousand crossings. The ferryman lost it once."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hb2_ferry_coin"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hb2_press_plate"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A press plate, inked"));
		Spec.Text = FString(TEXT("A press plate, inked and warm. The truth, in reverse, waiting for paper."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hb2_press_plate"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hb2_library_book"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A library book, returned"));
		Spec.Text = FString(TEXT("A library book, returned three years late. The card inside is in a young man's handwriting."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hb2_library_book"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_gold_banner"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A scrap of gold banner"));
		Spec.Text = FString(TEXT("A scrap of gold banner from the plaza, painted the morning after the gala."));
		Spec.FoundFlag = FName(TEXT("echo_echo_gold_banner"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_market_coin"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A market coin"));
		Spec.Text = FString(TEXT("A coin, worn smooth, from a market that opens at dawn in every timeline."));
		Spec.FoundFlag = FName(TEXT("echo_echo_market_coin"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_bridge_lamp"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A bridge lamp wick"));
		Spec.Text = FString(TEXT("A lamp wick, trimmed by hand. The bridge lamp still burns in S3."));
		Spec.FoundFlag = FName(TEXT("echo_echo_bridge_lamp"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_shop_candle"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A candle stub from the corner shop"));
		Spec.Text = FString(TEXT("A candle stub. The corner shop is whole in S5, and its door stays unlocked."));
		Spec.FoundFlag = FName(TEXT("echo_echo_shop_candle"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hub4_lily"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("White Lily"));
		Spec.Text = FString(TEXT("A white lily, pressed flat in a book \u2014 left over from the gala bouquet."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hub4_lily"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hub4_photo"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("Gala Photo"));
		Spec.Text = FString(TEXT("A print of the gala hall, the night before everything changed."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hub4_photo"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hub4_bandage"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("Clinic Bandage"));
		Spec.Text = FString(TEXT("A clean bandage, folded and waiting \u2014 the clinic never runs out of hope."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hub4_bandage"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hub4_key"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("Clock Key"));
		Spec.Text = FString(TEXT("A brass key, warm from the clockmaker's pocket \u2014 it winds the city."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hub4_key"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hub5_letter"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("Postman's Letter"));
		Spec.Text = FString(TEXT("A letter, never delivered \u2014 addressed to a house that is gone, in a hand that is still steady."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hub5_letter"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hub5_thimble"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("Tailor's Thimble"));
		Spec.Text = FString(TEXT("A thimble, worn smooth \u2014 the seamstress sews with it still, even when there is nothing left to mend."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hub5_thimble"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hub5_lens"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("Lighthouse Lens"));
		Spec.Text = FString(TEXT("A lens from the lighthouse lamp \u2014 cold glass that once threw light across the whole harbour."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hub5_lens"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hub5_honey"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("Honey Jar"));
		Spec.Text = FString(TEXT("A jar of honey, sealed and labelled in a careful hand \u2014 the first harvest of the city that came back."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hub5_honey"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hub6_ledger"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("Undertaker's Ledger"));
		Spec.Text = FString(TEXT("A ledger, kept in a careful hand \u2014 every burial, every name, written down so the dead stay counted."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hub6_ledger"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hub6_key"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("Clockmaker's Key"));
		Spec.Text = FString(TEXT("A brass key, worn smooth \u2014 the key that winds the ferry-office clock, and the ferry with it."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hub6_key"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hub6_manifest"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("Captain's Manifest"));
		Spec.Text = FString(TEXT("A manifest, folded small \u2014 the names of everyone the captain carried across the river under curfew."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hub6_manifest"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hub6_logbook"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("Daughter's Logbook"));
		Spec.Text = FString(TEXT("A logbook, kept in a young hand \u2014 every night the lamp was lit, written down beside her father's name."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hub6_logbook"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_bodega_receipt"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A receipt, 2010"));
		Spec.Text = FString(TEXT("A receipt for a delivery that never arrived \u2014 the shop closed before it came."));
		Spec.FoundFlag = FName(TEXT("echo_echo_bodega_receipt"));
		Spec.Map = FName(TEXT("L_Anchor_Bodega2010"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_isabella_earring"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("An earring, lost in the garden"));
		Spec.Text = FString(TEXT("An earring, lost in the garden the night she died. It should have been found years ago."));
		Spec.FoundFlag = FName(TEXT("echo_echo_isabella_earring"));
		Spec.Map = FName(TEXT("L_Anchor_RobberyNight"));
		Spec.VisibleStates.Add(FName(TEXT("S0")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_chicago_ticket_stub"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A streetcar ticket, Chicago"));
		Spec.Text = FString(TEXT("A streetcar ticket, punched twice. The neighbour boy's ride home, the night of the raid."));
		Spec.FoundFlag = FName(TEXT("echo_echo_chicago_ticket_stub"));
		Spec.Map = FName(TEXT("L_Anchor_Chicago1900s"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_luoyang_inkstone"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("An inkstone, Luoyang"));
		Spec.Text = FString(TEXT("An inkstone, worn smooth on one side. Someone signed a presentation with it."));
		Spec.FoundFlag = FName(TEXT("echo_echo_luoyang_inkstone"));
		Spec.Map = FName(TEXT("L_Historic_China105"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_kyoto_lantern"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A paper lantern, Kyoto"));
		Spec.Text = FString(TEXT("A paper lantern, still burning low. It burned all night, and nobody put it out."));
		Spec.FoundFlag = FName(TEXT("echo_echo_kyoto_lantern"));
		Spec.Map = FName(TEXT("L_Historic_Kyoto1867"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_syracuse_lever"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A lever, Syracuse"));
		Spec.Text = FString(TEXT("A wooden lever, by the wall. Archimedes drew it in the sand, then built it."));
		Spec.FoundFlag = FName(TEXT("echo_echo_syracuse_lever"));
		Spec.Map = FName(TEXT("L_Historic_Syracuse212"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_paper_sheet"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A sheet of paper, 105 CE"));
		Spec.Text = FString(TEXT("A sheet of paper, still damp. The first sheet, or close enough to it."));
		Spec.FoundFlag = FName(TEXT("echo_echo_paper_sheet"));
		Spec.Map = FName(TEXT("L_Historic_China105"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_pazzi_dagger"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A dagger, dropped in the Duomo"));
		Spec.Text = FString(TEXT("A dagger, dropped on the Duomo floor. It never reached Lorenzo."));
		Spec.FoundFlag = FName(TEXT("echo_echo_pazzi_dagger"));
		Spec.Map = FName(TEXT("L_Historic_Florence1478"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_ryoma_letter"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A letter, half-written, Kyoto"));
		Spec.Text = FString(TEXT("A letter about a Japan that does not exist yet. It got written, this time."));
		Spec.FoundFlag = FName(TEXT("echo_echo_ryoma_letter"));
		Spec.Map = FName(TEXT("L_Historic_Kyoto1867"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_reed_plan"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A reed plan, Saqqara"));
		Spec.Text = FString(TEXT("A plan drawn in reed ink: a pyramid, in steps. The first one ever drawn."));
		Spec.FoundFlag = FName(TEXT("echo_echo_reed_plan"));
		Spec.Map = FName(TEXT("L_Historic_Egypt2650"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_sand_circle"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A circle, drawn in sand"));
		Spec.Text = FString(TEXT("A circle in the sand, unbroken. The soldier's boot never landed in it."));
		Spec.FoundFlag = FName(TEXT("echo_echo_sand_circle"));
		Spec.Map = FName(TEXT("L_Historic_Syracuse212"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hypatia_scroll"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A scroll, Euclid's Elements"));
		Spec.Text = FString(TEXT("A scroll, on Euclid \u2014 Hypatia's commentary, copied by a student who stayed."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hypatia_scroll"));
		Spec.Map = FName(TEXT("L_Historic_Alexandria415"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_leonardo_sketch"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A sketch, a flying machine"));
		Spec.Text = FString(TEXT("A sketch, a wing, drawn in mirror writing. It never flew \u2014 but it was drawn."));
		Spec.FoundFlag = FName(TEXT("echo_echo_leonardo_sketch"));
		Spec.Map = FName(TEXT("L_Historic_Florence1503"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_ada_notes"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("Notes, on the Analytical Engine"));
		Spec.Text = FString(TEXT("Notes in the margin \u2014 the first algorithm, written before the machine existed."));
		Spec.FoundFlag = FName(TEXT("echo_echo_ada_notes"));
		Spec.Map = FName(TEXT("L_Historic_London1843"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_curie_notebook"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A notebook page, Paris"));
		Spec.Text = FString(TEXT("A notebook page, in her hand. It is a copy \u2014 the originals are too dangerous to touch."));
		Spec.FoundFlag = FName(TEXT("echo_echo_curie_notebook"));
		Spec.Map = FName(TEXT("L_Historic_Paris1898"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_turing_paper"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A paper, On Computable Numbers"));
		Spec.Text = FString(TEXT("A paper, on a machine that can be any machine. The ink is still fresh."));
		Spec.FoundFlag = FName(TEXT("echo_echo_turing_paper"));
		Spec.Map = FName(TEXT("L_Historic_Cambridge1936"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_gutenberg_page"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A printed page, Mainz"));
		Spec.Text = FString(TEXT("A page, printed \u2014 the letters are even, the ink is black, and no hand wrote it."));
		Spec.FoundFlag = FName(TEXT("echo_echo_gutenberg_page"));
		Spec.Map = FName(TEXT("L_Historic_Mainz1455"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_galileo_dialogue"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A book, the Dialogue"));
		Spec.Text = FString(TEXT("A book, banned and read anyway. The Earth moves, in print."));
		Spec.FoundFlag = FName(TEXT("echo_echo_galileo_dialogue"));
		Spec.Map = FName(TEXT("L_Historic_Rome1633"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_nightingale_rose"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A rose diagram, Scutari"));
		Spec.Text = FString(TEXT("A rose, drawn in colour \u2014 the deaths, counted by cause, honestly."));
		Spec.FoundFlag = FName(TEXT("echo_echo_nightingale_rose"));
		Spec.Map = FName(TEXT("L_Historic_Scutari1854"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_parks_transfer"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A bus transfer, Montgomery"));
		Spec.Text = FString(TEXT("A transfer, punched. The seat it came with is empty no longer."));
		Spec.FoundFlag = FName(TEXT("echo_echo_parks_transfer"));
		Spec.Map = FName(TEXT("L_Historic_Montgomery1955"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_johnson_sheet"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A trajectory sheet, Langley"));
		Spec.Text = FString(TEXT("A sheet, of numbers in pencil. Checked by hand. Flown, around the Earth."));
		Spec.FoundFlag = FName(TEXT("echo_echo_johnson_sheet"));
		Spec.Map = FName(TEXT("L_Historic_Langley1962"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_kepler_ellipse"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("An ellipse, drawn in chalk"));
		Spec.Text = FString(TEXT("An ellipse, in chalk. Mars moves on it, and the heavens are not perfect circles."));
		Spec.FoundFlag = FName(TEXT("echo_echo_kepler_ellipse"));
		Spec.Map = FName(TEXT("L_Historic_Prague1609"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_anning_fossil"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A fossil, from the cliff"));
		Spec.Text = FString(TEXT("A fossil, from the cliff \u2014 a long neck, four flippers, the first complete one."));
		Spec.FoundFlag = FName(TEXT("echo_echo_anning_fossil"));
		Spec.Map = FName(TEXT("L_Historic_Lyme1823"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_darwin_finch"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A finch, stuffed"));
		Spec.Text = FString(TEXT("A finch, stuffed. Its beak is the whole argument, in miniature."));
		Spec.FoundFlag = FName(TEXT("echo_echo_darwin_finch"));
		Spec.Map = FName(TEXT("L_Historic_Downe1859"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_newton_prism"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A prism, from the sill"));
		Spec.Text = FString(TEXT("A prism, from the sill. White light goes in, and colour comes out."));
		Spec.FoundFlag = FName(TEXT("echo_echo_newton_prism"));
		Spec.Map = FName(TEXT("L_Historic_Cambridge1687"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_tubman_lantern"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A lantern, shuttered"));
		Spec.Text = FString(TEXT("A lantern, shuttered. It signalled the boats, and the river carried them out."));
		Spec.FoundFlag = FName(TEXT("echo_echo_tubman_lantern"));
		Spec.Map = FName(TEXT("L_Historic_Combahee1863"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_copernicus_book"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A book, De revolutionibus, Frombork"));
		Spec.Text = FString(TEXT("A book, printed \u2014 the Earth moves, and it says so in print."));
		Spec.FoundFlag = FName(TEXT("echo_echo_copernicus_book"));
		Spec.Map = FName(TEXT("L_Historic_Frombork1543"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_mendel_peas"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A pea pod, split open, Brno"));
		Spec.Text = FString(TEXT("A pea pod, split open. Tall and short, three to one \u2014 the hidden trait, counted by hand."));
		Spec.FoundFlag = FName(TEXT("echo_echo_mendel_peas"));
		Spec.Map = FName(TEXT("L_Historic_Brno1865"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_pasteur_vial"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A vial, of weakened rabies, Paris"));
		Spec.Text = FString(TEXT("A vial, of weakened rabies. Dried fourteen days, and a boy lived because of it."));
		Spec.FoundFlag = FName(TEXT("echo_echo_pasteur_vial"));
		Spec.Map = FName(TEXT("L_Historic_Paris1885"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_goodall_grass"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A blade of grass, stripped, Gombe"));
		Spec.Text = FString(TEXT("A blade of grass, stripped. A chimpanzee's tool \u2014 the first one ever seen."));
		Spec.FoundFlag = FName(TEXT("echo_echo_goodall_grass"));
		Spec.Map = FName(TEXT("L_Historic_Gombe1960"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_carson_feather"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A robin's feather, Silver Spring"));
		Spec.Text = FString(TEXT("A feather, from a robin. The birds came back \u2014 the book said they would."));
		Spec.FoundFlag = FName(TEXT("echo_echo_carson_feather"));
		Spec.Map = FName(TEXT("L_Historic_SilverSpring1962"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_euclid_scroll"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A scroll, the Elements, Alexandria"));
		Spec.Text = FString(TEXT("A scroll, the Elements \u2014 thirteen books, and the world proved by hand."));
		Spec.FoundFlag = FName(TEXT("echo_echo_euclid_scroll"));
		Spec.Map = FName(TEXT("L_Historic_Alexandria300"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_pythagoras_tablet"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A tablet, the theorem, Croton"));
		Spec.Text = FString(TEXT("A tablet, the theorem \u2014 three, four, five, and the squares add up."));
		Spec.FoundFlag = FName(TEXT("echo_echo_pythagoras_tablet"));
		Spec.Map = FName(TEXT("L_Historic_Croton530"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_fleming_plate"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A petri dish, green, London"));
		Spec.Text = FString(TEXT("A petri dish, gone green \u2014 the mould, and the ring where nothing grows."));
		Spec.FoundFlag = FName(TEXT("echo_echo_fleming_plate"));
		Spec.Map = FName(TEXT("L_Historic_London1928"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_salk_vial"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A vial, the vaccine, Pittsburgh"));
		Spec.Text = FString(TEXT("A vial, the vaccine \u2014 grown, killed, tested, and the trial said so."));
		Spec.FoundFlag = FName(TEXT("echo_echo_salk_vial"));
		Spec.Map = FName(TEXT("L_Historic_Pittsburgh1955"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_franklin_photo"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A photograph, Photo 51, London"));
		Spec.Text = FString(TEXT("A photograph, Photo 51 \u2014 the X, and the helix it proves."));
		Spec.FoundFlag = FName(TEXT("echo_echo_franklin_photo"));
		Spec.Map = FName(TEXT("L_Historic_London1953"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_bell_receiver"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A receiver, pressed to an ear, Boston"));
		Spec.Text = FString(TEXT("A receiver, pressed to an ear. The first call came through it \u2014 'Mr. Watson, come here, I want you.'"));
		Spec.FoundFlag = FName(TEXT("echo_echo_bell_receiver"));
		Spec.Map = FName(TEXT("L_Historic_Boston1876"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_edison_bulb"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A bulb, still warm, Menlo Park"));
		Spec.Text = FString(TEXT("A bulb, still warm. A cotton thread, carbonized, burned thirteen and a half hours in it."));
		Spec.FoundFlag = FName(TEXT("echo_echo_edison_bulb"));
		Spec.Map = FName(TEXT("L_Historic_MenloPark1879"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_wright_flyer"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A photograph, twelve seconds, Kitty Hawk"));
		Spec.Text = FString(TEXT("A photograph, twelve seconds in the air. The Flyer is on the rail, and then it is not."));
		Spec.FoundFlag = FName(TEXT("echo_echo_wright_flyer"));
		Spec.Map = FName(TEXT("L_Historic_KittyHawk1903"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_earhart_vega"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A red Vega, on the grass, Harbour Grace"));
		Spec.Text = FString(TEXT("A red Vega, on the grass. One pilot, one aeroplane, 2,026 miles of ocean ahead of it."));
		Spec.FoundFlag = FName(TEXT("echo_echo_earhart_vega"));
		Spec.Map = FName(TEXT("L_Historic_HarbourGrace1932"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_armstrong_boot"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A bootprint, in grey dust, the Moon"));
		Spec.Text = FString(TEXT("A bootprint, in grey dust. The first step \u2014 one small step, and the world watching."));
		Spec.FoundFlag = FName(TEXT("echo_echo_armstrong_boot"));
		Spec.Map = FName(TEXT("L_Historic_Moon1969"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_tesla_patent"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A patent, 381,968, New York"));
		Spec.Text = FString(TEXT("A patent, dated May 1, 1888 \u2014 the electro-magnetic motor, and the field that turns."));
		Spec.FoundFlag = FName(TEXT("echo_echo_tesla_patent"));
		Spec.Map = FName(TEXT("L_Historic_NewYork1888"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_babbage_plan"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A plan, the Engine, London"));
		Spec.Text = FString(TEXT("A plan, for a machine that eats its own tail \u2014 the Store, the Mill, and the cards."));
		Spec.FoundFlag = FName(TEXT("echo_echo_babbage_plan"));
		Spec.Map = FName(TEXT("L_Historic_London1837"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_hopper_tape"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A tape, A-0, Philadelphia"));
		Spec.Text = FString(TEXT("A tape, of call numbers \u2014 the first compiler, and the machine that does the copying."));
		Spec.FoundFlag = FName(TEXT("echo_echo_hopper_tape"));
		Spec.Map = FName(TEXT("L_Historic_Philadelphia1952"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_braille_book"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A book, by means of dots, Paris"));
		Spec.Text = FString(TEXT("A book, by means of dots \u2014 six dots, and sixty-three characters, and a fingertip that reads."));
		Spec.FoundFlag = FName(TEXT("echo_echo_braille_book"));
		Spec.Map = FName(TEXT("L_Historic_Paris1829"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_ride_checklist"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A checklist, STS-7, Cape Canaveral"));
		Spec.Text = FString(TEXT("A checklist, for the launch \u2014 June 18, 1983, and the first American woman in space."));
		Spec.FoundFlag = FName(TEXT("echo_echo_ride_checklist"));
		Spec.Map = FName(TEXT("L_Historic_Canaveral1983"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_deli_receipt"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A receipt, Lucky Star Deli"));
		Spec.Text = FString(TEXT("A receipt from the Lucky Star Deli, 2010. Two coffees, one sandwich. Somebody's lunch, the day before everything changed."));
		Spec.FoundFlag = FName(TEXT("echo_echo_deli_receipt"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_dance_ticket"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A dance ticket, Miami High 1989"));
		Spec.Text = FString(TEXT("A ticket to the spring dance, Miami High, 1989. Somebody kept it in a library book for ten years."));
		Spec.FoundFlag = FName(TEXT("echo_echo_dance_ticket"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_radio_dial"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A radio dial card"));
		Spec.Text = FString(TEXT("A card with the FAR radio frequencies, written in pencil. The handwriting is Charlie's. The dial still works."));
		Spec.FoundFlag = FName(TEXT("echo_echo_radio_dial"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("echo_blue_tile"));
		Spec.Type = EEchoCollectibleType::Echo;
		Spec.Title = FString(TEXT("A blue ceramic tile"));
		Spec.Text = FString(TEXT("One blue ceramic tile, pried loose from the Miami High bathroom floor. Genuinely blue \u2014 the pattern tile in the gala was never this blue."));
		Spec.FoundFlag = FName(TEXT("echo_echo_blue_tile"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("S0"));
		Spec.Type = EEchoCollectibleType::Ledger;
		Spec.Title = FString(TEXT("RIVERS UNVEILS ECHO: 'THE CAR THAT THINKS'"));
		Spec.Text = FString(TEXT("The Lakemont Ledger, front page. Dr. Rivers unveils the Echo at the gala. The city celebrates. Nobody knows what happens that night."));
		Spec.FoundFlag = FName(TEXT("ledger_S0"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("S1"));
		Spec.Type = EEchoCollectibleType::Ledger;
		Spec.Title = FString(TEXT("BODEGA OWNER SAVED \u2014 'A MIRACLE ON DELANCEY'"));
		Spec.Text = FString(TEXT("The Ledger, front page. The bodega owner who should have died in 2010 is alive. The city calls it a miracle. Josh knows what it cost."));
		Spec.FoundFlag = FName(TEXT("ledger_S1"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("S1a"));
		Spec.Type = EEchoCollectibleType::Ledger;
		Spec.Title = FString(TEXT("SAVED BLOCK: RIVERSIDE REOPENS"));
		Spec.Text = FString(TEXT("The Ledger, front page. The block that burned in 1978 stands, and the city does not know why. A photograph shows a tenement that should be ash."));
		Spec.FoundFlag = FName(TEXT("ledger_S1a"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("S1b"));
		Spec.Type = EEchoCollectibleType::Ledger;
		Spec.Title = FString(TEXT("RIVERS INDUSTRIES TO REBUILD RIVERSIDE"));
		Spec.Text = FString(TEXT("The Ledger, front page. Rivers Industries announces a rebuild of Riverside. The logo is everywhere now. The city likes it."));
		Spec.FoundFlag = FName(TEXT("ledger_S1b"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("S2"));
		Spec.Type = EEchoCollectibleType::Ledger;
		Spec.Title = FString(TEXT("WAR COMES TO LAKEMONT: THE FRACTURE"));
		Spec.Text = FString(TEXT("The Ledger, front page. The city is split. The Death Squad patrols Delancey. The paper prints the casualty list in small type."));
		Spec.FoundFlag = FName(TEXT("ledger_S2"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("S2a"));
		Spec.Type = EEchoCollectibleType::Ledger;
		Spec.Title = FString(TEXT("THE ELEVATED IS GONE"));
		Spec.Text = FString(TEXT("The Ledger, front page. The Elevated extension was never built. The paper runs a photograph of an empty skyline and calls it progress."));
		Spec.FoundFlag = FName(TEXT("ledger_S2a"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("S3"));
		Spec.Type = EEchoCollectibleType::Ledger;
		Spec.Title = FString(TEXT("MARTIAL LAW DECLARED"));
		Spec.Text = FString(TEXT("The Ledger, front page. Martial law. The paper prints the decree in full and the protest photographs in none."));
		Spec.FoundFlag = FName(TEXT("ledger_S3"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("S3a"));
		Spec.Type = EEchoCollectibleType::Ledger;
		Spec.Title = FString(TEXT("NO HOME: THE FAMILIES WHO NEVER CAME"));
		Spec.Text = FString(TEXT("The Ledger, front page. Families who never moved to Lakemont. An empty house on every street. The paper does not ask why."));
		Spec.FoundFlag = FName(TEXT("ledger_S3a"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("S4"));
		Spec.Type = EEchoCollectibleType::Ledger;
		Spec.Title = FString(TEXT("LOCKDOWN: THE CITY HOLDS ITS BREATH"));
		Spec.Text = FString(TEXT("The Ledger, front page. Lockdown. The last free paper in Lakemont prints one line: 'We are still here.'"));
		Spec.FoundFlag = FName(TEXT("ledger_S4"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("S5"));
		Spec.Type = EEchoCollectibleType::Ledger;
		Spec.Title = FString(TEXT("A NEW MORNING IN LAKEMONT"));
		Spec.Text = FString(TEXT("The Ledger, front page. The city wakes up whole. Nobody remembers the war. Somebody, somewhere, remembers everything."));
		Spec.FoundFlag = FName(TEXT("ledger_S5"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("rivers_journal_1"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Rivers' journal \u2014 A1"));
		Spec.Text = FString(TEXT("Rivers, 2008: 'The machine works. I went back and I saved him. One life. That is all I wanted. Why does it feel like a debt?'"));
		Spec.FoundFlag = FName(TEXT("journal_rivers_journal_1"));
		Spec.Map = FName(TEXT("L_Trial1_Riverside2008"));
		Spec.Unlock = FName(TEXT("A1"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("rivers_journal_2"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Rivers' journal \u2014 A2"));
		Spec.Text = FString(TEXT("Rivers, 2010: 'I watched the bodega today. Not to change it \u2014 to remember it. The boy at the counter. He has his father's hands.'"));
		Spec.FoundFlag = FName(TEXT("journal_rivers_journal_2"));
		Spec.Map = FName(TEXT("L_Anchor_Bodega2010"));
		Spec.Unlock = FName(TEXT("A2"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("rivers_journal_3"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Rivers' journal \u2014 A3"));
		Spec.Text = FString(TEXT("Rivers, the night: 'I was there. I stood in the garden while it happened and I did nothing. The machine was not ready. That is the only excuse I have, and it is not one.'"));
		Spec.FoundFlag = FName(TEXT("journal_rivers_journal_3"));
		Spec.Map = FName(TEXT("L_Anchor_RobberyNight"));
		Spec.Unlock = FName(TEXT("A3"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("rivers_journal_4"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Rivers' journal \u2014 A4"));
		Spec.Text = FString(TEXT("Rivers, Chicago: 'Capone kept names. I keep names. A ledger is a kind of memory \u2014 the kind that survives the people in it.'"));
		Spec.FoundFlag = FName(TEXT("journal_rivers_journal_4"));
		Spec.Map = FName(TEXT("L_Anchor_Chicago1900s"));
		Spec.Unlock = FName(TEXT("A4"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("rivers_journal_5"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Rivers' journal \u2014 A6"));
		Spec.Text = FString(TEXT("Rivers, 1978: 'We saved thirty people and the fire still happened. The machine gives you a smaller tragedy and calls it a victory.'"));
		Spec.FoundFlag = FName(TEXT("journal_rivers_journal_5"));
		Spec.Map = FName(TEXT("L_Trial2_Riverside1978"));
		Spec.Unlock = FName(TEXT("A6"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("rivers_journal_6"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Rivers' journal \u2014 A7"));
		Spec.Text = FString(TEXT("Rivers, 1990s: 'The councilman blocked my funding for three years. I erased him in an afternoon. That is when I should have stopped.'"));
		Spec.FoundFlag = FName(TEXT("journal_rivers_journal_6"));
		Spec.Map = FName(TEXT("L_Trial3_Midtown1990s"));
		Spec.Unlock = FName(TEXT("A7"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("rivers_journal_7"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Rivers' journal \u2014 13b"));
		Spec.Text = FString(TEXT("Rivers, the ghost lab: 'The assistant asked me what the machine is for. I said: to undo one night. She did not ask which night. She knew.'"));
		Spec.FoundFlag = FName(TEXT("journal_rivers_journal_7"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("13b"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("rivers_journal_8"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Rivers' journal \u2014 E"));
		Spec.Text = FString(TEXT("Rivers, 1989: 'I am seventeen again and I do not know her yet. That is the gift and the punishment. Start over. Do it right this time.'"));
		Spec.FoundFlag = FName(TEXT("journal_rivers_journal_8"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.Unlock = FName(TEXT("E"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_journal_bodega"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 7"));
		Spec.Text = FString(TEXT("Josh, ch. 7: 'The bodega is open. The owner is alive. I did that \u2014 Rivers did that \u2014 and I do not know whether to be grateful or afraid.'"));
		Spec.FoundFlag = FName(TEXT("journal_hl_journal_bodega"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("7"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_journal_wall"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 12"));
		Spec.Text = FString(TEXT("Josh, ch. 12: 'The wall went up in a week. A week. I keep thinking: if a city can change that fast, it can change back that fast.'"));
		Spec.FoundFlag = FName(TEXT("journal_hl_journal_wall"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("12"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_journal_dog"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 7"));
		Spec.Text = FString(TEXT("Josh, ch. 7: 'The dog is still here. Every timeline, same dog, same corner. If the world can keep one thing, maybe it can keep the rest.'"));
		Spec.FoundFlag = FName(TEXT("journal_hl_journal_dog"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("7"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hb2_journal_ferry"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 7"));
		Spec.Text = FString(TEXT("Josh, ch. 7: 'The ferryman charges the same either way. The river is the one road the timeline cannot move, and that is either a comfort or a warning.'"));
		Spec.FoundFlag = FName(TEXT("journal_hb2_journal_ferry"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("7"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hb2_journal_shelter"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 12"));
		Spec.Text = FString(TEXT("Josh, ch. 12: 'The shelter is the only warm room in Lakemont. I sat with them. Nobody talked. That was the whole job, some nights.'"));
		Spec.FoundFlag = FName(TEXT("journal_hb2_journal_shelter"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("12"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hb2_journal_window"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 13b"));
		Spec.Text = FString(TEXT("Josh, ch. 13b: 'She will not come down. Her husband is in the basement. She is waiting, not hiding \u2014 and a lamp burns in her window now.'"));
		Spec.FoundFlag = FName(TEXT("journal_hb2_journal_window"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("13b"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hb2_journal_library"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. E"));
		Spec.Text = FString(TEXT("Josh, ch. E: 'The library is whole. The card is in a young man's handwriting, and he has not met her yet. Start over. Do it right this time.'"));
		Spec.FoundFlag = FName(TEXT("journal_hb2_journal_library"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("E"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hub3_note_sign"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. P"));
		Spec.Text = FString(TEXT("Field note \u2014 the sign painter: the banners were gold, the morning after the gala. The city believed, for one night."));
		Spec.FoundFlag = FName(TEXT("journal_hub3_note_sign"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("P"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hub3_note_market"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 7"));
		Spec.Text = FString(TEXT("Field note \u2014 the stallholder: thirty years in the same square. The timeline did not move her."));
		Spec.FoundFlag = FName(TEXT("journal_hub3_note_market"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("7"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hub3_note_bridge"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 12"));
		Spec.Text = FString(TEXT("Field note \u2014 the bridge keeper: he has lit the lamp every night since before the war. The war did not stop him."));
		Spec.FoundFlag = FName(TEXT("journal_hub3_note_bridge"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("12"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hub3_note_archive"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. E"));
		Spec.Text = FString(TEXT("Field note \u2014 the archivist: the 1900 ledger remembers the city before the wall. Nobody else does."));
		Spec.FoundFlag = FName(TEXT("journal_hub3_note_archive"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("E"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_hub4_lily"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. P"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the florist grows Isabella's lilies still."));
		Spec.FoundFlag = FName(TEXT("journal_journal_hub4_lily"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("P"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_hub4_photo"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 7"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the gala photo is the last picture before the wall."));
		Spec.FoundFlag = FName(TEXT("journal_journal_hub4_photo"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("7"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_hub4_bandage"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 12"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the clinic stays open because one doctor stays."));
		Spec.FoundFlag = FName(TEXT("journal_journal_hub4_bandage"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("12"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_hub4_key"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. E"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the clock ticks again, and the city keeps its time."));
		Spec.FoundFlag = FName(TEXT("journal_journal_hub4_key"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("E"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_hub5_letter"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. P"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the postman walks his round still, and the doors still open for him."));
		Spec.FoundFlag = FName(TEXT("journal_journal_hub5_letter"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("P"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_hub5_thimble"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 7"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the seamstress keeps the wedding dress ready, for a wedding that has not happened yet."));
		Spec.FoundFlag = FName(TEXT("journal_journal_hub5_thimble"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("7"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_hub5_lens"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 12"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the lighthouse lamp is dark, but the keeper keeps the oil ready."));
		Spec.FoundFlag = FName(TEXT("journal_journal_hub5_lens"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("12"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_hub5_honey"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. E"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the bees came back first. The honey is the proof."));
		Spec.FoundFlag = FName(TEXT("journal_journal_hub5_honey"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("E"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_hub6_ledger"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. P"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the undertaker keeps the ledger, and the dead are still named."));
		Spec.FoundFlag = FName(TEXT("journal_journal_hub6_ledger"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("P"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_hub6_key"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 7"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the ferry-office clock ticks again, and the ferry leaves on time."));
		Spec.FoundFlag = FName(TEXT("journal_journal_hub6_key"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("7"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_hub6_manifest"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 12"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the captain's crossing still runs, and the river still carries people."));
		Spec.FoundFlag = FName(TEXT("journal_journal_hub6_manifest"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("12"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_hub6_logbook"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. E"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the keeper's daughter keeps the log, and the lamp's history is still written."));
		Spec.FoundFlag = FName(TEXT("journal_journal_hub6_logbook"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("E"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_josh6_captain"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 9"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 Charlie asked about the captain's river. It is not on their map. I trust the river."));
		Spec.FoundFlag = FName(TEXT("journal_journal_josh6_captain"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.Unlock = FName(TEXT("9"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_josh6_clock"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 12"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the clockmaker sent his key. The harbour clock is the ferry's clock. I wound it."));
		Spec.FoundFlag = FName(TEXT("journal_journal_josh6_clock"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.Unlock = FName(TEXT("12"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_josh6_bell"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 13b"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 Ava asked what the telephone was for. I said her mother's voice. I hope that was the truth."));
		Spec.FoundFlag = FName(TEXT("journal_journal_josh6_bell"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.Unlock = FName(TEXT("13b"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_josh6_edison"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 13b"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 Dylan asked what the light bulb was for. I said the light is the point. The dark is still out there."));
		Spec.FoundFlag = FName(TEXT("journal_journal_josh6_edison"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.Unlock = FName(TEXT("13b"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_josh6_wright"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 13b"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 Charlie asked if the Squad will fly too. I said the sky belongs to everyone. I hope I believe it."));
		Spec.FoundFlag = FName(TEXT("journal_journal_josh6_wright"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.Unlock = FName(TEXT("13b"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_josh6_ledger"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 13b"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 Charlie brought word from Downtown: the undertaker's ledger. The dead will be counted. I promised."));
		Spec.FoundFlag = FName(TEXT("journal_journal_josh6_ledger"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.Unlock = FName(TEXT("13b"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_josh6_earhart"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 13c"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 Ava asked if I would have flown with Earhart. I said no one should cross an ocean alone."));
		Spec.FoundFlag = FName(TEXT("journal_journal_josh6_earhart"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.Unlock = FName(TEXT("13c"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_josh6_armstrong"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 13c"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 Dylan asked what the moon landing was. I said the step was the point. One small step."));
		Spec.FoundFlag = FName(TEXT("journal_journal_josh6_armstrong"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.Unlock = FName(TEXT("13c"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_josh6_scrip"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 13c"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 FAR pays in scrip now. I took it. Bandages and food. The safe house eats either way."));
		Spec.FoundFlag = FName(TEXT("journal_journal_josh6_scrip"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.Unlock = FName(TEXT("13c"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_josh6_type"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 13c"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 the apprentice sets the Squad's posters by day and ours by night. I would set ours."));
		Spec.FoundFlag = FName(TEXT("journal_journal_josh6_type"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.Unlock = FName(TEXT("13c"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_josh6_ice"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 13c"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 Charlie told me about the icehouse keeper. Ice is the only cold the Squad cannot ration."));
		Spec.FoundFlag = FName(TEXT("journal_journal_josh6_ice"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.Unlock = FName(TEXT("13c"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("journal_josh6_lamp"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 18"));
		Spec.Text = FString(TEXT("Josh's field note \u2014 Charlie told me about the keeper's daughter and her log. The lamp was lit. I believe her."));
		Spec.FoundFlag = FName(TEXT("journal_journal_josh6_lamp"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.Unlock = FName(TEXT("18"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("detail4_journal_1"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 7"));
		Spec.Text = FString(TEXT("Josh, ch. 7: 'The deli sign is still up. Lucky Star Deli, same menu board, same prices in pencil. The city changed around it and the sign did not notice.'"));
		Spec.FoundFlag = FName(TEXT("journal_detail4_journal_1"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.Unlock = FName(TEXT("7"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("detail4_journal_2"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 ch. 18"));
		Spec.Text = FString(TEXT("Josh, ch. 18: 'The dance poster is still on the wall. Spring dance, 1989. He is seventeen and he does not know her yet, and the poster knows it before he does.'"));
		Spec.FoundFlag = FName(TEXT("journal_detail4_journal_2"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.Unlock = FName(TEXT("18"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("anchor_note_a2"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 anchor A2"));
		Spec.Text = FString(TEXT("Josh, 2010: 'I watched my dad close the shop. The shutter, the till, the key under the mat. The robbers knew his routine. He never had a chance \u2014 and he never knew it.'"));
		Spec.FoundFlag = FName(TEXT("note_anchor_note_a2"));
		Spec.Map = FName(TEXT("L_Anchor_Bodega2010"));
		Spec.Unlock = FName(TEXT("A2"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("anchor_note_a3"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 anchor A3"));
		Spec.Text = FString(TEXT("Josh, the night: 'Rivers was in the garden. He watched it happen and did nothing, because the machine was not ready. I understand him now. I hate that I understand him.'"));
		Spec.FoundFlag = FName(TEXT("note_anchor_note_a3"));
		Spec.Map = FName(TEXT("L_Anchor_RobberyNight"));
		Spec.Unlock = FName(TEXT("A3"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("anchor_note_a4"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 anchor A4"));
		Spec.Text = FString(TEXT("Josh, Chicago: 'The squad took the ledger and left the apartment standing. They were careful. Careful is worse than cruel \u2014 cruel you can fight. Careful you can only watch.'"));
		Spec.FoundFlag = FName(TEXT("note_anchor_note_a4"));
		Spec.Map = FName(TEXT("L_Anchor_Chicago1900s"));
		Spec.Unlock = FName(TEXT("A4"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_1"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H1"));
		Spec.Text = FString(TEXT("Josh, Luoyang: 'Paper. He held it up and an emperor nodded. The Squad wanted the world to stay illiterate. It didn't.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_1"));
		Spec.Map = FName(TEXT("L_Historic_China105"));
		Spec.Unlock = FName(TEXT("H1"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_2"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H2"));
		Spec.Text = FString(TEXT("Josh, Florence: 'Giuliano died anyway. History took him, not the Squad. I keep thinking about which deaths are mine to stop.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_2"));
		Spec.Map = FName(TEXT("L_Historic_Florence1478"));
		Spec.Unlock = FName(TEXT("H2"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_3"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H3"));
		Spec.Text = FString(TEXT("Josh, Kyoto: 'Ryoma slipped out the back in the snow. The letters went with him. Some futures are worth a door held shut.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_3"));
		Spec.Map = FName(TEXT("L_Historic_Kyoto1867"));
		Spec.Unlock = FName(TEXT("H3"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_4"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H4"));
		Spec.Text = FString(TEXT("Josh, Saqqara: 'He said the plan must outlive him. It did. It outlived all of us, by four thousand years.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_4"));
		Spec.Map = FName(TEXT("L_Historic_Egypt2650"));
		Spec.Unlock = FName(TEXT("H4"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_5"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H5"));
		Spec.Text = FString(TEXT("Josh, Syracuse: 'Do not disturb my circles. He was right. Some things are worth standing in front of a sword for.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_5"));
		Spec.Map = FName(TEXT("L_Historic_Syracuse212"));
		Spec.Unlock = FName(TEXT("H5"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_6"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H6"));
		Spec.Text = FString(TEXT("Josh, Alexandria: 'She taught geometry while the city burned around her. The mob wanted her dead for knowing things. She kept teaching.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_6"));
		Spec.Map = FName(TEXT("L_Historic_Alexandria415"));
		Spec.Unlock = FName(TEXT("H6"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_7"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H7"));
		Spec.Text = FString(TEXT("Josh, Florence: 'He draws everything \u2014 wings, hands, smiles. The Squad wanted one sketch burned. They got paint on their shoes instead.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_7"));
		Spec.Map = FName(TEXT("L_Historic_Florence1503"));
		Spec.Unlock = FName(TEXT("H7"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_8"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H8"));
		Spec.Text = FString(TEXT("Josh, London: 'She wrote a program for a machine that did not exist yet. The first algorithm, and the Squad could not even read it.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_8"));
		Spec.Map = FName(TEXT("L_Historic_London1843"));
		Spec.Unlock = FName(TEXT("H8"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_9"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H9"));
		Spec.Text = FString(TEXT("Josh, Paris: 'She stirs pitchblende in a shed and finds a new element. The Squad wanted the glow gone. The glow stayed.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_9"));
		Spec.Map = FName(TEXT("L_Historic_Paris1898"));
		Spec.Unlock = FName(TEXT("H9"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_10"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H10"));
		Spec.Text = FString(TEXT("Josh, Cambridge: 'A machine that can be any machine. He wrote it down in 1936, and the Squad wanted the paper. The paper won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_10"));
		Spec.Map = FName(TEXT("L_Historic_Cambridge1936"));
		Spec.Unlock = FName(TEXT("H10"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_11"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H11"));
		Spec.Text = FString(TEXT("Josh, Mainz: 'He set the type backwards, and the words came out forwards. The Squad wanted the press. The press won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_11"));
		Spec.Map = FName(TEXT("L_Historic_Mainz1455"));
		Spec.Unlock = FName(TEXT("H11"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_12"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H12"));
		Spec.Text = FString(TEXT("Josh, Rome: 'An old man, on trial for saying the Earth moves. It moves. The trial could not stop it.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_12"));
		Spec.Map = FName(TEXT("L_Historic_Rome1633"));
		Spec.Unlock = FName(TEXT("H12"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_13"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H13"));
		Spec.Text = FString(TEXT("Josh, Scutari: 'She counted the dead honestly, and the counting changed everything. The lamp never went out.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_13"));
		Spec.Map = FName(TEXT("L_Historic_Scutari1854"));
		Spec.Unlock = FName(TEXT("H13"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_14"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H14"));
		Spec.Text = FString(TEXT("Josh, Montgomery: 'She stayed in her seat. That was her choice, not mine. I only stopped the man who wanted to stop her.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_14"));
		Spec.Map = FName(TEXT("L_Historic_Montgomery1955"));
		Spec.Unlock = FName(TEXT("H14"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_15"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H15"));
		Spec.Text = FString(TEXT("Josh, Langley: 'She checked the numbers by hand, and a man flew on them. The machine agreed with her. It always did.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_15"));
		Spec.Map = FName(TEXT("L_Historic_Langley1962"));
		Spec.Unlock = FName(TEXT("H15"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_16"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H16"));
		Spec.Text = FString(TEXT("Josh, Prague: 'He spent years on Mars, and the answer was an ellipse. The heavens are not perfect circles, and the book says so.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_16"));
		Spec.Map = FName(TEXT("L_Historic_Prague1609"));
		Spec.Unlock = FName(TEXT("H16"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_17"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H17"));
		Spec.Text = FString(TEXT("Josh, Lyme Regis: 'She reads stone like a book, and the cliff gave her a sea dragon. Twenty-four years old, and she found what the men missed.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_17"));
		Spec.Map = FName(TEXT("L_Historic_Lyme1823"));
		Spec.Unlock = FName(TEXT("H17"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_18"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H18"));
		Spec.Text = FString(TEXT("Josh, Down House: 'Twenty years he waited to publish, and the first printing sold out in a day. The finches were right all along.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_18"));
		Spec.Map = FName(TEXT("L_Historic_Downe1859"));
		Spec.Unlock = FName(TEXT("H18"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_19"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H19"));
		Spec.Text = FString(TEXT("Josh, Cambridge: 'One law, for the apple and the Moon. Halley had to talk him into printing it, and the world has run on it ever since.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_19"));
		Spec.Map = FName(TEXT("L_Historic_Cambridge1687"));
		Spec.Unlock = FName(TEXT("H19"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_20"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H20"));
		Spec.Text = FString(TEXT("Josh, Combahee: 'She scouted the river herself, and the boats came in on her lantern. The raid was hers. I only stopped the man who wanted to stop her.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_20"));
		Spec.Map = FName(TEXT("L_Historic_Combahee1863"));
		Spec.Unlock = FName(TEXT("H20"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_21"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H21"));
		Spec.Text = FString(TEXT("Josh, Frombork: 'He moved the Earth and put the Sun at the centre, and the Squad wanted the book. The book won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_21"));
		Spec.Map = FName(TEXT("L_Historic_Frombork1543"));
		Spec.Unlock = FName(TEXT("H21"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_22"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H22"));
		Spec.Text = FString(TEXT("Josh, Brno: 'He counted peas in their thousands, and the answer was three to one. The Squad wanted the notebook. The notebook won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_22"));
		Spec.Map = FName(TEXT("L_Historic_Brno1865"));
		Spec.Unlock = FName(TEXT("H22"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_23"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H23"));
		Spec.Text = FString(TEXT("Josh, Paris: 'He held a needle no one had ever tried, and a boy lived. The Squad wanted the vial. The vial won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_23"));
		Spec.Map = FName(TEXT("L_Historic_Paris1885"));
		Spec.Unlock = FName(TEXT("H23"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_24"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H24"));
		Spec.Text = FString(TEXT("Josh, Gombe: 'A chimpanzee fished for termites with a blade of grass, and the world had to admit only humans do not make tools. The Squad wanted the notes. The notes won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_24"));
		Spec.Map = FName(TEXT("L_Historic_Gombe1960"));
		Spec.Unlock = FName(TEXT("H24"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_25"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H25"));
		Spec.Text = FString(TEXT("Josh, Silver Spring: 'She counted the dead birds and wrote the book anyway, and the chemical companies called her a hysterical woman. The Squad wanted the manuscript. The manuscript won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_25"));
		Spec.Map = FName(TEXT("L_Historic_SilverSpring1962"));
		Spec.Unlock = FName(TEXT("H25"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_26"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H26"));
		Spec.Text = FString(TEXT("Josh, Alexandria: 'He proved the world with a straightedge and a compass, and the Squad wanted the scroll. The scroll won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_26"));
		Spec.Map = FName(TEXT("L_Historic_Alexandria300"));
		Spec.Unlock = FName(TEXT("H26"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_27"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H27"));
		Spec.Text = FString(TEXT("Josh, Croton: 'He drew a triangle in the sand and proved the world is numbers, and the Squad wanted the tablet. The tablet won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_27"));
		Spec.Map = FName(TEXT("L_Historic_Croton530"));
		Spec.Unlock = FName(TEXT("H27"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_28"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H28"));
		Spec.Text = FString(TEXT("Josh, London: 'He came back from holiday and the plate had gone green, and the green killed the bacteria. The Squad wanted the plate. The plate won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_28"));
		Spec.Map = FName(TEXT("L_Historic_London1928"));
		Spec.Unlock = FName(TEXT("H28"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_29"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H29"));
		Spec.Text = FString(TEXT("Josh, Pittsburgh: 'He grew the virus, killed it, and tested it on nearly two million children, and the trial said it worked. The Squad wanted the vials. The vials won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_29"));
		Spec.Map = FName(TEXT("L_Historic_Pittsburgh1955"));
		Spec.Unlock = FName(TEXT("H29"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_30"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H30"));
		Spec.Text = FString(TEXT("Josh, London: 'She took the photograph that showed the double helix, and the men who read it did not ask her. The Squad wanted the film. The film won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_30"));
		Spec.Map = FName(TEXT("L_Historic_London1953"));
		Spec.Unlock = FName(TEXT("H30"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_31"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H31"));
		Spec.Text = FString(TEXT("Josh, Boston: 'He spoke into a box of wire, and his assistant heard him in the next room. The Squad wanted the call. The call won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_31"));
		Spec.Map = FName(TEXT("L_Historic_Boston1876"));
		Spec.Unlock = FName(TEXT("H31"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_32"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H32"));
		Spec.Text = FString(TEXT("Josh, Menlo Park: 'He tried two thousand filaments, and a piece of sewing thread was the one. The Squad wanted the bulb. The bulb won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_32"));
		Spec.Map = FName(TEXT("L_Historic_MenloPark1879"));
		Spec.Unlock = FName(TEXT("H32"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_33"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H33"));
		Spec.Text = FString(TEXT("Josh, Kitty Hawk: 'Twelve seconds, a hundred and twenty feet, and a photograph. The Squad wanted the Flyer. The Flyer won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_33"));
		Spec.Map = FName(TEXT("L_Historic_KittyHawk1903"));
		Spec.Unlock = FName(TEXT("H33"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_34"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H34"));
		Spec.Text = FString(TEXT("Josh, Harbour Grace: 'She flew an ocean alone, with a leaking tank and ice on the wings. The Squad wanted the Vega. The Vega won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_34"));
		Spec.Map = FName(TEXT("L_Historic_HarbourGrace1932"));
		Spec.Unlock = FName(TEXT("H34"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_35"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H35"));
		Spec.Text = FString(TEXT("Josh, the Moon: 'He stepped off the ladder and into grey dust, and the whole world was watching. The Squad wanted the Eagle. The Eagle won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_35"));
		Spec.Map = FName(TEXT("L_Historic_Moon1969"));
		Spec.Unlock = FName(TEXT("H35"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_36"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H36"));
		Spec.Text = FString(TEXT("Josh, New York: 'He wound a coil and the field turned, and the motor needed no commutator. The Squad wanted the patent. The patent won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_36"));
		Spec.Map = FName(TEXT("L_Historic_NewYork1888"));
		Spec.Unlock = FName(TEXT("H36"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_37"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H37"));
		Spec.Text = FString(TEXT("Josh, London: 'He drew a machine that could do any sum, and the cards told it what to do. The Squad wanted the plans. The plans won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_37"));
		Spec.Map = FName(TEXT("L_Historic_London1837"));
		Spec.Unlock = FName(TEXT("H37"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_38"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H38"));
		Spec.Text = FString(TEXT("Josh, Philadelphia: 'She taught the machine to do its own copying, and the copying stopped being the work. The Squad wanted the tape. The tape won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_38"));
		Spec.Map = FName(TEXT("L_Historic_Philadelphia1952"));
		Spec.Unlock = FName(TEXT("H38"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_39"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H39"));
		Spec.Text = FString(TEXT("Josh, Paris: 'He was fifteen, and he cut twelve dots down to six, and the blind could read. The Squad wanted the book. The book won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_39"));
		Spec.Map = FName(TEXT("L_Historic_Paris1829"));
		Spec.Unlock = FName(TEXT("H39"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("historic_note_40"));
		Spec.Type = EEchoCollectibleType::Journal;
		Spec.Title = FString(TEXT("Josh's field note \u2014 historic H40"));
		Spec.Text = FString(TEXT("Josh, Cape Canaveral: 'She flew with four men and a checklist, and came home with the first step taken. The Squad wanted the launch. The launch won.'"));
		Spec.FoundFlag = FName(TEXT("note_historic_note_40"));
		Spec.Map = FName(TEXT("L_Historic_Canaveral1983"));
		Spec.Unlock = FName(TEXT("H40"));
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("fieldnote_market"));
		Spec.Type = EEchoCollectibleType::FieldNote;
		Spec.Title = FString(TEXT("Field note \u2014 the market"));
		Spec.Text = FString(TEXT("The market hides you until it doesn't. A crate dropped at the right second is worth more than a gun."));
		Spec.FoundFlag = FName(TEXT("fieldnote_market"));
		Spec.Map = NAME_None;
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = FName(TEXT("J9B.1a"));
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("fieldnote_holdout"));
		Spec.Type = EEchoCollectibleType::FieldNote;
		Spec.Title = FString(TEXT("Field note \u2014 holding a door"));
		Spec.Text = FString(TEXT("Sixty seconds is a long time when someone is burning papers behind you. Ducking is not cowardice. It is the plan."));
		Spec.FoundFlag = FName(TEXT("fieldnote_holdout"));
		Spec.Map = NAME_None;
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = FName(TEXT("J13.1"));
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("fieldnote_hall"));
		Spec.Type = EEchoCollectibleType::FieldNote;
		Spec.Title = FString(TEXT("Field note \u2014 Ava's calls"));
		Spec.Text = FString(TEXT("Ava says when the hall is clear. You move when she says, not when you feel brave. That is the whole lesson."));
		Spec.FoundFlag = FName(TEXT("fieldnote_hall"));
		Spec.Map = NAME_None;
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = FName(TEXT("J15.3"));
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("fieldnote_spider"));
		Spec.Type = EEchoCollectibleType::FieldNote;
		Spec.Title = FString(TEXT("Field note \u2014 above the beam"));
		Spec.Text = FString(TEXT("The spider searches the floor, never the ceiling. Stay up high. Hold your breath when the beam comes around."));
		Spec.FoundFlag = FName(TEXT("fieldnote_spider"));
		Spec.Map = NAME_None;
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = FName(TEXT("J16.1a"));
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("fieldnote_smoke"));
		Spec.Type = EEchoCollectibleType::FieldNote;
		Spec.Title = FString(TEXT("Field note \u2014 fire and smoke"));
		Spec.Text = FString(TEXT("In smoke you listen, you don't look. The man you can't see is the one firing at the sound of you."));
		Spec.FoundFlag = FName(TEXT("fieldnote_smoke"));
		Spec.Map = NAME_None;
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = FName(TEXT("T2B.10"));
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("fieldnote_alley"));
		Spec.Type = EEchoCollectibleType::FieldNote;
		Spec.Title = FString(TEXT("Field note \u2014 the way out"));
		Spec.Text = FString(TEXT("Every raid misses a way out. The alley gap, the boarded window, the roof nobody looks at. Find it before you need it."));
		Spec.FoundFlag = FName(TEXT("fieldnote_alley"));
		Spec.Map = NAME_None;
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = FName(TEXT("A4B.2"));
		Spec.Companion = NAME_None;
		Spec.ExpiresState = NAME_None;
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("dylan_bodega"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan past the bodega."));
		Spec.Text = FString(TEXT("My dad used to buy cigarettes here. Before the night. Before all of it. / He is still in there, you know. In 2010. Stacking shelves. / Then let's make sure 2010 stays a good year for somebody."));
		Spec.FoundFlag = FName(TEXT("talked_dylan_bodega"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S1a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("My dad used to buy cigarettes here. Before the night. Before all of it."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("He is still in there, you know. In 2010. Stacking shelves."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Then let's make sure 2010 stays a good year for somebody."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("dylan_sewers"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan through the sewers."));
		Spec.Text = FString(TEXT("You ever think about how we got here? Sewers. Again. / Every plan we have starts in a sewer. That cannot be a coincidence. / Next time, I pick the plan. It starts on a beach."));
		Spec.FoundFlag = FName(TEXT("talked_dylan_sewers"));
		Spec.Map = FName(TEXT("L_Josh_Sewers"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("You ever think about how we got here? Sewers. Again."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Every plan we have starts in a sewer. That cannot be a coincidence."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Next time, I pick the plan. It starts on a beach."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("dylan_miami"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan outside Miami High."));
		Spec.Text = FString(TEXT("1989. Palm trees. No Death Squad. I could get used to this. / Do not get used to it. That is how you lose it. / Relax. I am just saying \u2014 the weather is better here."));
		Spec.FoundFlag = FName(TEXT("talked_dylan_miami"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("1989. Palm trees. No Death Squad. I could get used to this."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Do not get used to it. That is how you lose it."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Relax. I am just saying \u2014 the weather is better here."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("charlie_wall"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie along the wall."));
		Spec.Text = FString(TEXT("They put the wall up in a week. A week. That is how fast a city can change. / And how fast can it change back? / That is the question, isn't it. Ask me again after the march."));
		Spec.FoundFlag = FName(TEXT("talked_charlie_wall"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("They put the wall up in a week. A week. That is how fast a city can change."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("And how fast can it change back?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("That is the question, isn't it. Ask me again after the march."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("charlie_far"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie in the FAR warehouse."));
		Spec.Text = FString(TEXT("The warehouse was a furniture depot. Now it is a revolution. Same shelves. / You make it sound easy. / It is not easy. It is just necessary. There is a difference."));
		Spec.FoundFlag = FName(TEXT("talked_charlie_far"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("The warehouse was a furniture depot. Now it is a revolution. Same shelves."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("You make it sound easy."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("It is not easy. It is just necessary. There is a difference."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("charlie_campus"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie through the campus lab."));
		Spec.Text = FString(TEXT("The spider is in there. I can hear it. / Then we do this fast, and we do it together. / Together. That is the whole plan, Josh. It always was."));
		Spec.FoundFlag = FName(TEXT("talked_charlie_campus"));
		Spec.Map = FName(TEXT("L_Josh_Campus"));
		Spec.VisibleStates.Add(FName(TEXT("S4")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S4"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("The spider is in there. I can hear it."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Then we do this fast, and we do it together."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Together. That is the whole plan, Josh. It always was."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("ava_riverside"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava through Riverside."));
		Spec.Text = FString(TEXT("I used to walk this street to school. It looks the same. It is not the same. / What do you remember? / Everything. That is the problem with remembering \u2014 you cannot un-remember."));
		Spec.FoundFlag = FName(TEXT("talked_ava_riverside"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S2a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("I used to walk this street to school. It looks the same. It is not the same."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("What do you remember?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Everything. That is the problem with remembering \u2014 you cannot un-remember."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("ava_far"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava in the FAR warehouse."));
		Spec.Text = FString(TEXT("If this goes wrong, I want you to know \u2014 I chose this. Nobody made me. / It is not going wrong. / Say that again when we are on the other side of the wall."));
		Spec.FoundFlag = FName(TEXT("talked_ava_far"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("If this goes wrong, I want you to know \u2014 I chose this. Nobody made me."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("It is not going wrong."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Say that again when we are on the other side of the wall."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("ava_miami"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava outside the library."));
		Spec.Text = FString(TEXT("1989. He is in there, and he does not know me yet. / He will. That is the whole point. / Then let's go introduce ourselves. Properly, this time."));
		Spec.FoundFlag = FName(TEXT("talked_ava_miami"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("1989. He is in there, and he does not know me yet."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("He will. That is the whole point."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Then let's go introduce ourselves. Properly, this time."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("far_intro"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Walk with the FAR leader in the warehouse."));
		Spec.Text = FString(TEXT("You are the boy who remembers. We have been waiting for you. / Waiting for what? / For somebody who knows what the city used to be. That is rarer than a gun."));
		Spec.FoundFlag = FName(TEXT("talked_far_intro"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S2a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("You are the boy who remembers. We have been waiting for you."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Waiting for what?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("For somebody who knows what the city used to be. That is rarer than a gun."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("far_bridge"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Walk with the FAR leader on the bridge."));
		Spec.Text = FString(TEXT("The bridge is the only way across. They know it. We know it. That is the whole war. / Then we take the bridge. / We take it together, or we do not take it at all."));
		Spec.FoundFlag = FName(TEXT("talked_far_bridge"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("The bridge is the only way across. They know it. We know it. That is the whole war."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Then we take the bridge."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("We take it together, or we do not take it at all."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("far_final"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Walk with the FAR leader before the rescue."));
		Spec.Text = FString(TEXT("The boxed-in protesters have twelve hours. Maybe less. / Then we have twelve hours. / No. We have one boy who remembers, and twelve hours. That is more than we had yesterday."));
		Spec.FoundFlag = FName(TEXT("talked_far_final"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.VisibleStates.Add(FName(TEXT("S4")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S4"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("The boxed-in protesters have twelve hours. Maybe less."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Then we have twelve hours."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("No. We have one boy who remembers, and twelve hours. That is more than we had yesterday."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_conv_dylan_seam"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan to the seam alley."));
		Spec.Text = FString(TEXT("Witmore said the timeline is thin here. I can feel it. Like a draught. / The ghost lab is on the other side of that door. The door that is not a door. / Then let's remember where it is. Thin places are the ones that move."));
		Spec.FoundFlag = FName(TEXT("talked_hl_conv_dylan_seam"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S1a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Witmore said the timeline is thin here. I can feel it. Like a draught."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("The ghost lab is on the other side of that door. The door that is not a door."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Then let's remember where it is. Thin places are the ones that move."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_conv_dylan_fracture"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan through fractured Riverside."));
		Spec.Text = FString(TEXT("My dad's shop survived 2010. It did not survive this. / The shop is still there. In S1. I remember it. / Then hold on to that. Somebody has to remember the good version."));
		Spec.FoundFlag = FName(TEXT("talked_hl_conv_dylan_fracture"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S2a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("My dad's shop survived 2010. It did not survive this."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("The shop is still there. In S1. I remember it."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Then hold on to that. Somebody has to remember the good version."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_conv_dylan_safehouse"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan to the safe house."));
		Spec.Text = FString(TEXT("Knock twice. Say the street, not the name. That is the rule now. / Your family used to live three streets from here. / Used to. That is the word that hurts. Used to."));
		Spec.FoundFlag = FName(TEXT("talked_hl_conv_dylan_safehouse"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Knock twice. Say the street, not the name. That is the rule now."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Your family used to live three streets from here."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Used to. That is the word that hurts. Used to."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_conv_charlie_protest"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie to the protest line."));
		Spec.Text = FString(TEXT("Two thousand people, and the wall does not care. That is why we are here. / What if they open fire? / Then we remember who fired. That is what the Ledger is for."));
		Spec.FoundFlag = FName(TEXT("talked_hl_conv_charlie_protest"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Two thousand people, and the wall does not care. That is why we are here."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("What if they open fire?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Then we remember who fired. That is what the Ledger is for."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_conv_charlie_checkpoint"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie past the checkpoint."));
		Spec.Text = FString(TEXT("Papers. Keep moving. That is the whole city now, in three words. / The FAR moves people through here every night. / And every morning the checkpoint is still here. Both things are true."));
		Spec.FoundFlag = FName(TEXT("talked_hl_conv_charlie_checkpoint"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Papers. Keep moving. That is the whole city now, in three words."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("The FAR moves people through here every night."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("And every morning the checkpoint is still here. Both things are true."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_conv_charlie_south"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie through South in lockdown."));
		Spec.Text = FString(TEXT("The triage tent is the only place in the city that is still honest. / The spiders patrol this street now. / Then we walk it anyway. Somebody has to."));
		Spec.FoundFlag = FName(TEXT("talked_hl_conv_charlie_south"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S4")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S4"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("The triage tent is the only place in the city that is still honest."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("The spiders patrol this street now."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Then we walk it anyway. Somebody has to."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_conv_ava_bodega"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava to the bodega."));
		Spec.Text = FString(TEXT("He is alive. The owner. I keep coming back to look at him, like he might vanish. / He will not vanish. Not in this state. / That is the thing about states, Josh. They pass."));
		Spec.FoundFlag = FName(TEXT("talked_hl_conv_ava_bodega"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S1a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("He is alive. The owner. I keep coming back to look at him, like he might vanish."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("He will not vanish. Not in this state."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("That is the thing about states, Josh. They pass."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_conv_ava_harbor"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava to the closed pier."));
		Spec.Text = FString(TEXT("The harbor is closed. My father used to fish off this pier. / He still does. In S1. I saw him mending nets. / Then I will hold on to S1. It is the only one that still has him in it."));
		Spec.FoundFlag = FName(TEXT("talked_hl_conv_ava_harbor"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S2a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("The harbor is closed. My father used to fish off this pier."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("He still does. In S1. I saw him mending nets."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Then I will hold on to S1. It is the only one that still has him in it."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_conv_ava_wall"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava along the wall."));
		Spec.Text = FString(TEXT("If this goes wrong, I want you to know \u2014 I chose this. Nobody made me. / It is not going wrong. / Say that again when we are on the other side of the wall."));
		Spec.FoundFlag = FName(TEXT("talked_hl_conv_ava_wall"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("If this goes wrong, I want you to know \u2014 I chose this. Nobody made me."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("It is not going wrong."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Say that again when we are on the other side of the wall."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_conv_far_basement"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Walk with the FAR leader in the basement."));
		Spec.Text = FString(TEXT("You are the boy who remembers. We have been waiting for you. / Waiting for what? / For somebody who knows what the city used to be. That is rarer than a gun."));
		Spec.FoundFlag = FName(TEXT("talked_hl_conv_far_basement"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S2a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("You are the boy who remembers. We have been waiting for you."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Waiting for what?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("For somebody who knows what the city used to be. That is rarer than a gun."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_conv_far_roof"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Walk with the FAR leader on the wall roof."));
		Spec.Text = FString(TEXT("The jammer goes here. One roof, one night, and the whole city hears us. / And if they hear us, they come for us. / They are already coming for us. That is why we climb."));
		Spec.FoundFlag = FName(TEXT("talked_hl_conv_far_roof"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("The jammer goes here. One roof, one night, and the whole city hears us."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("And if they hear us, they come for us."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("They are already coming for us. That is why we climb."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hl_conv_far_restored"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Walk with the FAR leader through restored Riverside."));
		Spec.Text = FString(TEXT("The city woke up whole. Nobody remembers the war. Somebody has to. / I remember. All of it. / Then the FAR is done marching, and you are done remembering alone."));
		Spec.FoundFlag = FName(TEXT("talked_hl_conv_far_restored"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("The city woke up whole. Nobody remembers the war. Somebody has to."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("I remember. All of it."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("Then the FAR is done marching, and you are done remembering alone."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("dylan_paper"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan past the library."));
		Spec.Text = FString(TEXT("The library's oldest paper is dated 105 CE. It should not exist. / It exists because someone held it up in the light, two thousand years ago. / You did that. Say it out loud sometime \u2014 it helps."));
		Spec.FoundFlag = FName(TEXT("talked_dylan_paper"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.VisibleStates.Add(FName(TEXT("S3a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S4"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("The library's oldest paper is dated 105 CE. It should not exist."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("It exists because someone held it up in the light, two thousand years ago."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("You did that. Say it out loud sometime \u2014 it helps."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("charlie_medici"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie past the museum."));
		Spec.Text = FString(TEXT("The museum has a Medici wing now. And a bell they ring on Easter. / Lorenzo lived. The bell is the receipt. / A receipt for a life. I will take that deal every time."));
		Spec.FoundFlag = FName(TEXT("talked_charlie_medici"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("The museum has a Medici wing now. And a bell they ring on Easter."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Lorenzo lived. The bell is the receipt."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("A receipt for a life. I will take that deal every time."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("ava_ryoma"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava past the archive."));
		Spec.Text = FString(TEXT("The archive has two letters from Ryoma now. Two. Same handwriting, same night. / One is the original. One is the copy I carried out in the snow. / History doubled him. You doubled him. Remember that when it gets hard."));
		Spec.FoundFlag = FName(TEXT("talked_ava_ryoma"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.VisibleStates.Add(FName(TEXT("S3a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S4"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("The archive has two letters from Ryoma now. Two. Same handwriting, same night."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("One is the original. One is the copy I carried out in the snow."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("History doubled him. You doubled him. Remember that when it gets hard."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("far_imhotep"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Walk with the FAR leader past the museum."));
		Spec.Text = FString(TEXT("The step-pyramid plan is in the museum. And a chisel, labelled wrong. / Imhotep lived. The plan outlived him by four thousand years. / Then build like that. Build something that outlives the people trying to stop it."));
		Spec.FoundFlag = FName(TEXT("talked_far_imhotep"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("The step-pyramid plan is in the museum. And a chisel, labelled wrong."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Imhotep lived. The plan outlived him by four thousand years."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("Then build like that. Build something that outlives the people trying to stop it."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("dylan_archimedes"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan past the library."));
		Spec.Text = FString(TEXT("The library has Archimedes' circles now. Drawn twice. Same hand, two thousand years apart. / Once in the sand, once on paper. The sand one is gone. The paper one is ours. / Drawn twice means remembered twice. That is the whole job, isn't it."));
		Spec.FoundFlag = FName(TEXT("talked_dylan_archimedes"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.VisibleStates.Add(FName(TEXT("S3a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S4"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("The library has Archimedes' circles now. Drawn twice. Same hand, two thousand years apart."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Once in the sand, once on paper. The sand one is gone. The paper one is ours."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Drawn twice means remembered twice. That is the whole job, isn't it."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("charlie_bodega_key"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie past the bodega."));
		Spec.Text = FString(TEXT("The bodega is a ruin. But the wall still has your note in it, and the key still fits. / 2010. He closed the shop the same way every night. The robbers knew his routine. / Then we change the routine. That is what you do now \u2014 you change routines."));
		Spec.FoundFlag = FName(TEXT("talked_charlie_bodega_key"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("The bodega is a ruin. But the wall still has your note in it, and the key still fits."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("2010. He closed the shop the same way every night. The robbers knew his routine."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Then we change the routine. That is what you do now \u2014 you change routines."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("d4_deli_sign"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan past the Lucky Star Deli."));
		Spec.Text = FString(TEXT("The deli menu board still lists the same sandwiches. Same prices, in pencil. / My dad used to eat here. Before the night. Before all of it. / Then the sign stays. Whatever else we change, the sign stays."));
		Spec.FoundFlag = FName(TEXT("talked_d4_deli_sign"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S1a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("The deli menu board still lists the same sandwiches. Same prices, in pencil."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("My dad used to eat here. Before the night. Before all of it."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Then the sign stays. Whatever else we change, the sign stays."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("d4_payphone"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan past the payphone."));
		Spec.Text = FString(TEXT("The payphone still works. I checked. Nobody calls anybody anymore, but it works. / Who would you call? / Nobody. That is the point \u2014 in this city, the phone that works is the one nobody uses."));
		Spec.FoundFlag = FName(TEXT("talked_d4_payphone"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S2a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("The payphone still works. I checked. Nobody calls anybody anymore, but it works."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Who would you call?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Nobody. That is the point \u2014 in this city, the phone that works is the one nobody uses."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("d4_far_poster"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie past the FAR poster wall."));
		Spec.Text = FString(TEXT("We pasted these up in one night. Five hundred posters, and the wall held them all. / The squad tears them down by morning. / They do. And we paste them up again by night. That is the whole war, Josh."));
		Spec.FoundFlag = FName(TEXT("talked_d4_far_poster"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("We pasted these up in one night. Five hundred posters, and the wall held them all."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("The squad tears them down by morning."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("They do. And we paste them up again by night. That is the whole war, Josh."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("d4_sewer_arrow"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie through the sewers."));
		Spec.Text = FString(TEXT("The arrow is still there. Somebody painted it in a hurry and it still points the right way. / FAR painted it? / Somebody did. In a sewer, an arrow is a promise."));
		Spec.FoundFlag = FName(TEXT("talked_d4_sewer_arrow"));
		Spec.Map = FName(TEXT("L_Josh_Sewers"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("The arrow is still there. Somebody painted it in a hurry and it still points the right way."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("FAR painted it?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Somebody did. In a sewer, an arrow is a promise."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("d4_radio_far"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Walk with the FAR leader by the radio."));
		Spec.Text = FString(TEXT("The radio is older than the revolution. It still picks up the Ledger's frequency. / Does anybody listen? / Everybody listens. Nobody admits it. That is how a city survives martial law."));
		Spec.FoundFlag = FName(TEXT("talked_d4_radio_far"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("The radio is older than the revolution. It still picks up the Ledger's frequency."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Does anybody listen?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("Everybody listens. Nobody admits it. That is how a city survives martial law."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("d4_dance_poster"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava past the gym dance poster."));
		Spec.Text = FString(TEXT("Spring dance, 1989. Somebody kept this poster up for ten years. / He is in there. Seventeen. He does not know me yet. / He will. And when he does, ask him to dance. Properly, this time."));
		Spec.FoundFlag = FName(TEXT("talked_d4_dance_poster"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Spring dance, 1989. Somebody kept this poster up for ten years."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("He is in there. Seventeen. He does not know me yet."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("He will. And when he does, ask him to dance. Properly, this time."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("d4_library_books"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava in the library."));
		Spec.Text = FString(TEXT("The bookshelf is full of books nobody read. Except one \u2014 the library card says Rivers. / He read. That is the whole point of him, isn't it. He read. / Then let's make sure he keeps reading. That is the plan now."));
		Spec.FoundFlag = FName(TEXT("talked_d4_library_books"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("The bookshelf is full of books nobody read. Except one \u2014 the library card says Rivers."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("He read. That is the whole point of him, isn't it. He read."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Then let's make sure he keeps reading. That is the plan now."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("d4_park_regrowth"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan through the regrown park."));
		Spec.Text = FString(TEXT("Look at this. Grass. Real grass, not the dry stuff. The park grew back. / Ten years. The city forgot the war and the grass remembered the rain. / That is the ending, Josh. Not a speech. Grass."));
		Spec.FoundFlag = FName(TEXT("talked_d4_park_regrowth"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Look at this. Grass. Real grass, not the dry stuff. The park grew back."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Ten years. The city forgot the war and the grass remembered the rain."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("That is the ending, Josh. Not a speech. Grass."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hb2_conv_dylan_ferry"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan to the ferry pier."));
		Spec.Text = FString(TEXT("The river is the one road they cannot move. My dad used to say that about Delancey. / The ferryman charges the same either way. / Then let's pay it. Some roads are worth the fare."));
		Spec.FoundFlag = FName(TEXT("talked_hb2_conv_dylan_ferry"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S1a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("The river is the one road they cannot move. My dad used to say that about Delancey."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("The ferryman charges the same either way."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Then let's pay it. Some roads are worth the fare."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hb2_conv_charlie_press"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie to the basement press."));
		Spec.Text = FString(TEXT("Ink and paper. That is the whole revolution, when the radio is jammed. / The wall comes down one page at a time? / One page at a time. Somebody has to print them."));
		Spec.FoundFlag = FName(TEXT("talked_hb2_conv_charlie_press"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Ink and paper. That is the whole revolution, when the radio is jammed."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("The wall comes down one page at a time?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("One page at a time. Somebody has to print them."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hb2_conv_ava_window"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava past the ruined window."));
		Spec.Text = FString(TEXT("She will not come down. I understand that. Waiting is a kind of fighting. / Her husband is in the basement. / Then we leave food, and we keep leaving it. That is the plan."));
		Spec.FoundFlag = FName(TEXT("talked_hb2_conv_ava_window"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S4")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S4"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("She will not come down. I understand that. Waiting is a kind of fighting."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Her husband is in the basement."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Then we leave food, and we keep leaving it. That is the plan."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hb2_conv_far_library"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Walk with the FAR leader in the reset library."));
		Spec.Text = FString(TEXT("The city woke up whole. Nobody remembers the war. Somebody has to. / The books came back. The card came back. / Then read it. A whole library is no good unread."));
		Spec.FoundFlag = FName(TEXT("talked_hb2_conv_far_library"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("The city woke up whole. Nobody remembers the war. Somebody has to."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("The books came back. The card came back."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("Then read it. A whole library is no good unread."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hub3_talk_painter"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Ask Dylan what he thinks of the banners."));
		Spec.Text = FString(TEXT("Gold is a choice. The city chose to believe, for one night. / One night is enough, sometimes. / It has to be. It is all the gala gave us."));
		Spec.FoundFlag = FName(TEXT("talked_hub3_talk_painter"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S0")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S0"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Gold is a choice. The city chose to believe, for one night."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("One night is enough, sometimes."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("It has to be. It is all the gala gave us."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hub3_talk_stallholder"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Ask Charlie about the market."));
		Spec.Text = FString(TEXT("She has sold here for thirty years. The timeline did not move her. / Thirty years. That is longer than the war. / That is the point. The market outlasted it."));
		Spec.FoundFlag = FName(TEXT("talked_hub3_talk_stallholder"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S1a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("She has sold here for thirty years. The timeline did not move her."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Thirty years. That is longer than the war."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("That is the point. The market outlasted it."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hub3_talk_keeper"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Ask Ava about the bridge lamp."));
		Spec.Text = FString(TEXT("He lights it every night. Before the war, after the war. It does not matter. / It matters to the river. / It matters to everyone crossing it after dark."));
		Spec.FoundFlag = FName(TEXT("talked_hub3_talk_keeper"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S2a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S2a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("He lights it every night. Before the war, after the war. It does not matter."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("It matters to the river."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("It matters to everyone crossing it after dark."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("hub3_talk_archivist"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Ask the FAR leader about the archive."));
		Spec.Text = FString(TEXT("The archive remembers what the city forgot. That is why the Squad never found it. / And the 1978 file? / A boy, saved from a fire. That is all it says. That is enough."));
		Spec.FoundFlag = FName(TEXT("talked_hub3_talk_archivist"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("The archive remembers what the city forgot. That is why the Squad never found it."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("And the 1978 file?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("A boy, saved from a fire. That is all it says. That is enough."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("conv_hub4_florist"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Ask Dylan about the florist."));
		Spec.Text = FString(TEXT("The lilies were Isabella's. / She bought them every Friday? / Every Friday. The florist kept growing them after she was gone."));
		Spec.FoundFlag = FName(TEXT("talked_conv_hub4_florist"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S0")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S0"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("The lilies were Isabella's."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("She bought them every Friday?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Every Friday. The florist kept growing them after she was gone."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("conv_hub4_photographer"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Ask Charlie about the photographer."));
		Spec.Text = FString(TEXT("The gala photo is the last one before the wall. / And the march negative? / That one stays in the drawer until the city is ready for it."));
		Spec.FoundFlag = FName(TEXT("talked_conv_hub4_photographer"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S1a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("The gala photo is the last one before the wall."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("And the march negative?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("That one stays in the drawer until the city is ready for it."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("conv_hub4_doctor"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Ask Ava about the doctor."));
		Spec.Text = FString(TEXT("She stays because nobody else will. / The harbour has no hospital? / It has her. That is not enough, but it is what there is."));
		Spec.FoundFlag = FName(TEXT("talked_conv_hub4_doctor"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S2a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S2a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("She stays because nobody else will."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("The harbour has no hospital?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("It has her. That is not enough, but it is what there is."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("conv_hub4_clockmaker"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Ask the FAR leader about the clockmaker."));
		Spec.Text = FString(TEXT("The clock ticks again. / After all those years? / A city that keeps its time is a city that is alive."));
		Spec.FoundFlag = FName(TEXT("talked_conv_hub4_clockmaker"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("The clock ticks again."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("After all those years?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("A city that keeps its time is a city that is alive."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("conv_hub5_postman"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Ask Dylan about the postman."));
		Spec.Text = FString(TEXT("The postman walks the same round every day. / Even now? / Especially now. The letters are the only thing the city still delivers on time."));
		Spec.FoundFlag = FName(TEXT("talked_conv_hub5_postman"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S0")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S0"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("The postman walks the same round every day."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Even now?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Especially now. The letters are the only thing the city still delivers on time."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("conv_hub5_seamstress"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Ask Charlie about the seamstress."));
		Spec.Text = FString(TEXT("The wedding dress is still in the window. / Nobody bought it? / She is not selling it. She is keeping it ready."));
		Spec.FoundFlag = FName(TEXT("talked_conv_hub5_seamstress"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S1a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("The wedding dress is still in the window."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Nobody bought it?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("She is not selling it. She is keeping it ready."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("conv_hub5_lighthouse"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Ask Ava about the lighthouse keeper."));
		Spec.Text = FString(TEXT("He keeps the lamp ready, even dark. / Why? / Because the ships do not care who is on the throne. They care about the light."));
		Spec.FoundFlag = FName(TEXT("talked_conv_hub5_lighthouse"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S2a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S2a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("He keeps the lamp ready, even dark."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Why?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Because the ships do not care who is on the throne. They care about the light."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("conv_hub5_beekeeper"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Ask the FAR leader about the beekeeper."));
		Spec.Text = FString(TEXT("The bees came back first. / Before the people? / Before the people. That is how we knew the city was coming back."));
		Spec.FoundFlag = FName(TEXT("talked_conv_hub5_beekeeper"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("The bees came back first."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Before the people?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("Before the people. That is how we knew the city was coming back."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("conv_hub6_undertaker"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Ask Dylan about the undertaker."));
		Spec.Text = FString(TEXT("The undertaker writes every name down. / Even the ones the Squad wants forgotten? / Especially those. That is the whole point of the ledger."));
		Spec.FoundFlag = FName(TEXT("talked_conv_hub6_undertaker"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S0")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S0"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("The undertaker writes every name down."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Even the ones the Squad wants forgotten?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Especially those. That is the whole point of the ledger."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("conv_hub6_clockmaker"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Ask Charlie about the clockmaker."));
		Spec.Text = FString(TEXT("The ferry-office clock stopped the night they took the river. / And now? / Now it ticks. The ferry leaves on time, and the people know when to come."));
		Spec.FoundFlag = FName(TEXT("talked_conv_hub6_clockmaker"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S1a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S1a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("The ferry-office clock stopped the night they took the river."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("And now?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Now it ticks. The ferry leaves on time, and the people know when to come."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("conv_hub6_captain"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Ask Ava about the ferry captain."));
		Spec.Text = FString(TEXT("He carries people across the river under curfew. / Does the Squad know? / The river is not on their map. That is why it works."));
		Spec.FoundFlag = FName(TEXT("talked_conv_hub6_captain"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S2a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S2a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("He carries people across the river under curfew."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Does the Squad know?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("The river is not on their map. That is why it works."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("conv_hub6_daughter"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Ask the FAR leader about the keeper's daughter."));
		Spec.Text = FString(TEXT("She keeps the log her father started. / The lamp and the record? / Together. The light, and the proof the light was lit."));
		Spec.FoundFlag = FName(TEXT("talked_conv_hub6_daughter"));
		Spec.Map = FName(TEXT("L_Hub_Lakemont"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("She keeps the log her father started."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("The lamp and the record?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("Together. The light, and the proof the light was lit."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh2_conv_ava_sewers"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava past the planning room."));
		Spec.Text = FString(TEXT("My marks are on the plan now. If this goes wrong, it goes wrong with my name on it. / It will not go wrong. / Then say that again when we are on the other side of the wall."));
		Spec.FoundFlag = FName(TEXT("talked_josh2_conv_ava_sewers"));
		Spec.Map = FName(TEXT("L_Josh_Sewers"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S3"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("My marks are on the plan now. If this goes wrong, it goes wrong with my name on it."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("It will not go wrong."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Then say that again when we are on the other side of the wall."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh2_conv_charlie_roof"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie past the sewer junction."));
		Spec.Text = FString(TEXT("The roofs. I am just saying \u2014 the roofs do not flood. / The sewers are the plan. / Fine. But when it floods, I get to say I told you so. In writing."));
		Spec.FoundFlag = FName(TEXT("talked_josh2_conv_charlie_roof"));
		Spec.Map = FName(TEXT("L_Josh_Sewers"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S3"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("The roofs. I am just saying \u2014 the roofs do not flood."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("The sewers are the plan."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Fine. But when it floods, I get to say I told you so. In writing."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh2_conv_dylan_smoke"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan in the FAR warehouse."));
		Spec.Text = FString(TEXT("What you said in the smoke \u2014 I am still carrying it. / Then carry it with me. It is lighter that way. / After. We are getting to after, Josh. I can feel it."));
		Spec.FoundFlag = FName(TEXT("talked_josh2_conv_dylan_smoke"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("What you said in the smoke \u2014 I am still carrying it."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Then carry it with me. It is lighter that way."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("After. We are getting to after, Josh. I can feel it."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh2_conv_far_leader"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("FAR leader \u2014 Walk with the FAR leader by the hatch."));
		Spec.Text = FString(TEXT("You gave me your name. That is not nothing, in a war where nobody has one. / Then use it. I am not hiding anymore. / Good. The plan needs a name on it. It has one now."));
		Spec.FoundFlag = FName(TEXT("talked_josh2_conv_far_leader"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("FAR leader"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("You gave me your name. That is not nothing, in a war where nobody has one."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Then use it. I am not hiding anymore."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("FAR leader"));
			Line.Text = FString(TEXT("Good. The plan needs a name on it. It has one now."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh2_conv_charlie_elevator"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie by the glass elevator."));
		Spec.Text = FString(TEXT("The elevator music. It is terrible, and I am going to miss it. / Hum it, then. One more time, before the doors open. / See? Even the elevator cannot stop us now."));
		Spec.FoundFlag = FName(TEXT("talked_josh2_conv_charlie_elevator"));
		Spec.Map = FName(TEXT("L_Josh_Campus"));
		Spec.VisibleStates.Add(FName(TEXT("S4")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S4"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("The elevator music. It is terrible, and I am going to miss it."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Hum it, then. One more time, before the doors open."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("See? Even the elevator cannot stop us now."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh2_conv_dylan_lab"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan outside the lab."));
		Spec.Text = FString(TEXT("He apologised. A man like that, apologising \u2014 I did not expect it. / Neither did I. That is why I said what I said. / Then whatever happens in there \u2014 we heard him. That counts for something."));
		Spec.FoundFlag = FName(TEXT("talked_josh2_conv_dylan_lab"));
		Spec.Map = FName(TEXT("L_Josh_Campus"));
		Spec.VisibleStates.Add(FName(TEXT("S4")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S4"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("He apologised. A man like that, apologising \u2014 I did not expect it."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Neither did I. That is why I said what I said."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Then whatever happens in there \u2014 we heard him. That counts for something."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh3_conv_dylan_corner"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan on the corner, after the neighbour."));
		Spec.Text = FString(TEXT("The neighbour saw you. She thinks you need sleep. / She is not wrong. I have not slept since the world changed. / Then sleep after. The billboard is not going anywhere. Probably."));
		Spec.FoundFlag = FName(TEXT("talked_josh3_conv_dylan_corner"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S3"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("The neighbour saw you. She thinks you need sleep."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("She is not wrong. I have not slept since the world changed."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Then sleep after. The billboard is not going anywhere. Probably."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh3_conv_charlie_market"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie past the market, after the guide's price."));
		Spec.Text = FString(TEXT("The guide wants medicine. We are promising medicine. We do not have medicine. / We have a clinic. The FAR has a clinic. That counts. / Then it counts. But if he asks me for a bandage, I am hiding behind you."));
		Spec.FoundFlag = FName(TEXT("talked_josh3_conv_charlie_market"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S3"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("The guide wants medicine. We are promising medicine. We do not have medicine."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("We have a clinic. The FAR has a clinic. That counts."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Then it counts. But if he asks me for a bandage, I am hiding behind you."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh3_conv_dylan_warehouse"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan in the warehouse, after the test."));
		Spec.Text = FString(TEXT("You told her about the rig. Or you did not. Either way, she knows something. / She knows what I told her. That is enough. / It is. For now. Secrets keep, until they do not."));
		Spec.FoundFlag = FName(TEXT("talked_josh3_conv_dylan_warehouse"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("You told her about the rig. Or you did not. Either way, she knows something."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("She knows what I told her. That is enough."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("It is. For now. Secrets keep, until they do not."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh3_conv_ava_rig"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava by the rig, after the crossed wires."));
		Spec.Text = FString(TEXT("My wires hold. His wires hold. The rig hums either way. / Then why did you rewire them? / Because mine hold better. And because he needed to see me do it."));
		Spec.FoundFlag = FName(TEXT("talked_josh3_conv_ava_rig"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("My wires hold. His wires hold. The rig hums either way."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Then why did you rewire them?"));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Because mine hold better. And because he needed to see me do it."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh3_conv_charlie_stairs"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie on the stairs, after the joke."));
		Spec.Text = FString(TEXT("Race you to the lab. Loser buys the victory dinner. I am still winning, by the way. / You are out of breath. That is not winning. / Out of breath, still winning. That is the whole trick."));
		Spec.FoundFlag = FName(TEXT("talked_josh3_conv_charlie_stairs"));
		Spec.Map = FName(TEXT("L_Josh_Campus"));
		Spec.VisibleStates.Add(FName(TEXT("S4")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S4"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Race you to the lab. Loser buys the victory dinner. I am still winning, by the way."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("You are out of breath. That is not winning."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Out of breath, still winning. That is the whole trick."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh3_conv_dylan_miami"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan at Miami High, after the doubt."));
		Spec.Text = FString(TEXT("We are not them. I keep saying it, and it keeps being true. / Then say it again in the library. He needs to hear it too. / He will. And if he does not, we are still not them."));
		Spec.FoundFlag = FName(TEXT("talked_josh3_conv_dylan_miami"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("We are not them. I keep saying it, and it keeps being true."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Then say it again in the library. He needs to hear it too."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("He will. And if he does not, we are still not them."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh4_conv_ava_survivor"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava through Riverside, after the survivor."));
		Spec.Text = FString(TEXT("You told him the truth. I would have lied. That is the difference between us. / A lie would have sent him out into the bombs. / Then the truth is the difference. Keep it."));
		Spec.FoundFlag = FName(TEXT("talked_josh4_conv_ava_survivor"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S3"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("You told him the truth. I would have lied. That is the difference between us."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("A lie would have sent him out into the bombs."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Then the truth is the difference. Keep it."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh4_conv_dylan_letter"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan across the district, after the letter."));
		Spec.Text = FString(TEXT("A letter across the district. You carry other people's lives now, Josh. / It is one letter. It weighs nothing. / It weighs everything to the person waiting for it."));
		Spec.FoundFlag = FName(TEXT("talked_josh4_conv_dylan_letter"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S3"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("A letter across the district. You carry other people's lives now, Josh."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("It is one letter. It weighs nothing."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("It weighs everything to the person waiting for it."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh4_conv_ava_jump"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava by the rig, before the first jump."));
		Spec.Text = FString(TEXT("Do not wait up. That is what you said. I am still waiting up. / Then wait up. I will be back before dark. / You had better be. The rig is nothing without the person who jumps."));
		Spec.FoundFlag = FName(TEXT("talked_josh4_conv_ava_jump"));
		Spec.Map = FName(TEXT("L_Josh_FAR"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S3a"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Do not wait up. That is what you said. I am still waiting up."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Then wait up. I will be back before dark."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("You had better be. The rig is nothing without the person who jumps."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh4_conv_charlie_door"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie at the manhole, before the door."));
		Spec.Text = FString(TEXT("A door. A patrol. A minute. You make it sound easy, and it never is. / It is easy if we move like we mean it. / Then move like you mean it. I am right behind you."));
		Spec.FoundFlag = FName(TEXT("talked_josh4_conv_charlie_door"));
		Spec.Map = FName(TEXT("L_Josh_Sewers"));
		Spec.VisibleStates.Add(FName(TEXT("S3")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S4"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("A door. A patrol. A minute. You make it sound easy, and it never is."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("It is easy if we move like we mean it."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Then move like you mean it. I am right behind you."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh4_conv_dylan_school"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan in the hall, before the library."));
		Spec.Text = FString(TEXT("The kid by the lockers knows everybody. That is how school works, Josh. / Then we ask the kid by the lockers. / We ask everybody. That is how we find him."));
		Spec.FoundFlag = FName(TEXT("talked_josh4_conv_dylan_school"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("The kid by the lockers knows everybody. That is how school works, Josh."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Then we ask the kid by the lockers."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("We ask everybody. That is how we find him."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh4_conv_ava_home"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava at home, after mom's question."));
		Spec.Text = FString(TEXT("Your mom asked where you were. I told her school. That is what you would have said. / School. That is what I always say. / Then school it is. For now. She will ask again."));
		Spec.FoundFlag = FName(TEXT("talked_josh4_conv_ava_home"));
		Spec.Map = FName(TEXT("L_Prologue_Gala"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Your mom asked where you were. I told her school. That is what you would have said."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("School. That is what I always say."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Then school it is. For now. She will ask again."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh5_conv_ava_neighbour"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Ava \u2014 Walk with Ava through Riverside, after the neighbour's door."));
		Spec.Text = FString(TEXT("You answered the door. I would have stayed quiet. That is the difference between us. / She was looking for her son. You do not stay quiet for that. / Then the door is the difference. Keep answering it."));
		Spec.FoundFlag = FName(TEXT("talked_josh5_conv_ava_neighbour"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Ava"));
		Spec.ExpiresState = FName(TEXT("S3"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("You answered the door. I would have stayed quiet. That is the difference between us."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("She was looking for her son. You do not stay quiet for that."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Ava"));
			Line.Text = FString(TEXT("Then the door is the difference. Keep answering it."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh5_conv_dylan_radio"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan across the district, after the radio."));
		Spec.Text = FString(TEXT("The radio played the old anthem. The world that had fifty colonies, on a radio. / Then the radio remembers what the world forgot. / Then we keep the radio. Memory is a weapon, and we are short on those."));
		Spec.FoundFlag = FName(TEXT("talked_josh5_conv_dylan_radio"));
		Spec.Map = FName(TEXT("L_Josh_Riverside"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S3"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("The radio played the old anthem. The world that had fifty colonies, on a radio."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("Then the radio remembers what the world forgot."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Then we keep the radio. Memory is a weapon, and we are short on those."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh5_conv_charlie_weakspot"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie in the planning room, after the weak spot."));
		Spec.Text = FString(TEXT("You named the weak spot. Ava looked at you like you had just drawn the map yourself. / A named weak spot is a strong spot. She said so. / Then name them all. We will be unstoppable, and slightly late."));
		Spec.FoundFlag = FName(TEXT("talked_josh5_conv_charlie_weakspot"));
		Spec.Map = FName(TEXT("L_Josh_Sewers"));
		Spec.VisibleStates.Add(FName(TEXT("S2")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S3"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("You named the weak spot. Ava looked at you like you had just drawn the map yourself."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("A named weak spot is a strong spot. She said so."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Then name them all. We will be unstoppable, and slightly late."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh5_conv_dylan_manhole"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan at the manhole, after going first."));
		Spec.Text = FString(TEXT("You went first. I watched you drop in, and I thought: he is braver than he looks. / I am exactly as brave as I look. The manhole is only dark for a second. / Then next time I go first. Bravery is a rota, Josh."));
		Spec.FoundFlag = FName(TEXT("talked_josh5_conv_dylan_manhole"));
		Spec.Map = FName(TEXT("L_Josh_Sewers"));
		Spec.VisibleStates.Add(FName(TEXT("S3a")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S4"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("You went first. I watched you drop in, and I thought: he is braver than he looks."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("I am exactly as brave as I look. The manhole is only dark for a second."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Then next time I go first. Bravery is a rota, Josh."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh5_conv_dylan_date"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Dylan \u2014 Walk with Dylan in the lab, after the wrong date."));
		Spec.Text = FString(TEXT("1992 on the dial, 1989 on the wall. You knew, and you told me anyway. / I did not know which one was real. I still do not. / Then we jump into the wrong year together. That is the plan now."));
		Spec.FoundFlag = FName(TEXT("talked_josh5_conv_dylan_date"));
		Spec.Map = FName(TEXT("L_Josh_Campus"));
		Spec.VisibleStates.Add(FName(TEXT("S4")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Dylan"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("1992 on the dial, 1989 on the wall. You knew, and you told me anyway."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("I did not know which one was real. I still do not."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Dylan"));
			Line.Text = FString(TEXT("Then we jump into the wrong year together. That is the plan now."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	{
		FEchoCollectibleSpec Spec;
		Spec.CollectibleId = FName(TEXT("josh5_conv_charlie_miami"));
		Spec.Type = EEchoCollectibleType::Conversation;
		Spec.Title = FString(TEXT("Charlie \u2014 Walk with Charlie in the hall, before the library."));
		Spec.Text = FString(TEXT("Miami High. Pastels, lockers, and a kid in the library who does not know he is the villain yet. / He is not the villain yet. That is the whole point of us being here. / Then we talk to him. You are good at talking, Josh. I am good at jokes."));
		Spec.FoundFlag = FName(TEXT("talked_josh5_conv_charlie_miami"));
		Spec.Map = FName(TEXT("L_Miami1989"));
		Spec.VisibleStates.Add(FName(TEXT("S5")));
		Spec.Unlock = NAME_None;
		Spec.UnlockBeat = NAME_None;
		Spec.Companion = FName(TEXT("Charlie"));
		Spec.ExpiresState = FName(TEXT("S5"));
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Miami High. Pastels, lockers, and a kid in the library who does not know he is the villain yet."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Josh"));
			Line.Text = FString(TEXT("He is not the villain yet. That is the whole point of us being here."));
			Spec.Lines.Add(Line);
		}
		{
			FEchoCollectibleLine Line;
			Line.Speaker = FString(TEXT("Charlie"));
			Line.Text = FString(TEXT("Then we talk to him. You are good at talking, Josh. I am good at jokes."));
			Spec.Lines.Add(Line);
		}
		Collectibles.Add(Spec.CollectibleId, Spec);
	}
	return Collectibles;
}
