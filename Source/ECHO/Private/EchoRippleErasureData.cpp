// Ripple-erasure data for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_ripple_erasure_data.py
// Mirrors hub_life.py hub_erased_on_ripple: 19 non-empty forward pairs, 11 erasable hub conversations (of 12).

#include "EchoRippleErasureData.h"

const TArray<FName>& FEchoRippleErasureData::GetErasedConversationsForRipple(ETimelineState FromState, ETimelineState ToState)
{
	// hub_life.py hub_erased_on_ripple, called for
	// every forward (from, to) pair in TL.ORDER.
	// Pairs sharing a list share one array (each hub
	// conversation is available in exactly one state,
	// so the list depends only on the state left).
	static const TArray<FName> None;
	static const TArray<FName> S1Erased = { TEXT("hl_conv_dylan_seam"), TEXT("hl_conv_ava_bodega") };
	static const TArray<FName> S2Erased = { TEXT("hl_conv_dylan_fracture"), TEXT("hl_conv_ava_harbor"), TEXT("hl_conv_far_basement") };
	static const TArray<FName> S3Erased = { TEXT("hl_conv_charlie_protest"), TEXT("hl_conv_ava_wall"), TEXT("hl_conv_far_roof") };
	static const TArray<FName> S3aErased = { TEXT("hl_conv_dylan_safehouse"), TEXT("hl_conv_charlie_checkpoint") };
	static const TArray<FName> S4Erased = { TEXT("hl_conv_charlie_south") };

	switch (FromState)
	{
	case ETimelineState::S1:
		switch (ToState)
		{
		case ETimelineState::S1a: return S1Erased;
		case ETimelineState::S1b: return S1Erased;
		case ETimelineState::S2: return S1Erased;
		case ETimelineState::S2a: return S1Erased;
		case ETimelineState::S3: return S1Erased;
		case ETimelineState::S3a: return S1Erased;
		case ETimelineState::S4: return S1Erased;
		case ETimelineState::S5: return S1Erased;
		default: break;
		}
		break;
	case ETimelineState::S2:
		switch (ToState)
		{
		case ETimelineState::S2a: return S2Erased;
		case ETimelineState::S3: return S2Erased;
		case ETimelineState::S3a: return S2Erased;
		case ETimelineState::S4: return S2Erased;
		case ETimelineState::S5: return S2Erased;
		default: break;
		}
		break;
	case ETimelineState::S3:
		switch (ToState)
		{
		case ETimelineState::S3a: return S3Erased;
		case ETimelineState::S4: return S3Erased;
		case ETimelineState::S5: return S3Erased;
		default: break;
		}
		break;
	case ETimelineState::S3a:
		switch (ToState)
		{
		case ETimelineState::S4: return S3aErased;
		case ETimelineState::S5: return S3aErased;
		default: break;
		}
		break;
	case ETimelineState::S4:
		switch (ToState)
		{
		case ETimelineState::S5: return S4Erased;
		default: break;
		}
		break;
	default: break;
	}
	return None;
}
