// Ripple-erasure data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_ripple_erasure_data.py
// The Python directors are the source of truth
// (hub_life.py hub_erased_on_ripple, called by
// game_state.py advance_timeline — the hub conversations a
// ripple kills: available in the state the move leaves, not
// available in the state it lands in, not yet talked — 19
// non-empty forward pairs, 11 erasable conversations out of
// the 12 hub conversations; hl_conv_far_restored, the S5-only
// walk, is never erased). This file mirrors every pair, so
// the C++ time-travel manager (code sprint 40) writes the
// same conversation ids into the save's ErasedLog on a shift
// that the Python directors write. Plain member assignment
// is not needed here — the table is static arrays returned
// by a switch, the same shape as
// FEchoTimelineData::GetErasedQuestsForState — so nothing
// here depends on USTRUCT aggregate rules.
//
// Only the 12 HUB_CONVERSATIONS are ever erased. The other
// 70 conversations expire by the conversations_for rule but
// are never written to the Erased log by the Python
// directors, so they are never written by C++ either. A
// conversation that was already talked is never erased
// (the hub_erased_on_ripple talked filter — the manager
// applies it against the save's talked_<id> flags before
// writing), and an id already in the ErasedLog is never
// written twice (the game_state.py dedupe-by-id rule — the
// manager applies it too). The entry written is the same
// FEchoErasedEntry the quest erasures use (id, from state,
// to state) — the Python erased_log entry is an untyped
// (id, from, to) tuple, and the C++ save loader writes the
// entry's id as the first element of the triple either way,
// so a conversation id round-trips exactly like a quest id.

#pragma once

#include "CoreMinimal.h"
#include "EchoTimelineTypes.h"
#include "EchoRippleErasureData.generated.h"

// Static access to the generated ripple-erasure table.
struct FEchoRippleErasureData
{
	// The hub conversations a ripple kills: available in
	// FromState, not available in ToState
	// (hub_life.py hub_erased_on_ripple). Empty for a
	// same-state or backward pair (the manager refuses a
	// backward shift before consulting this table), for a
	// state no conversation is left behind in (S0, S1a, S1b,
	// S2a, S5), and for Invalid. The list is the raw table
	// list — the talked filter and the ErasedLog dedupe are
	// the caller's job (ATimeTravelManager::
	// ErasedConversationsForShift applies both), because the
	// table cannot see the save.
	static const TArray<FName>& GetErasedConversationsForRipple(ETimelineState FromState, ETimelineState ToState);
};
