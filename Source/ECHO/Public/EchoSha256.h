// SHA-256 for ECHO (Unreal 5.8) — code sprint 13 (ECHO-CODE-13).
//
// A small self-contained SHA-256 (FIPS 180-4), written here because
// UE's public crypto API does not expose one — the save loader's
// header has said so since sprint 4 ("the checksum is read but NOT
// verified: the Python checksum is SHA-256, which is not in UE's
// public crypto API"). This class closes that gap: the loader's new
// WritePythonSave uses it to sign a Python save exactly the way
// game_state.py _save_checksum does (SHA-256 over the canonical
// JSON, first 16 hex chars).
//
// No external library is pulled in: the constants and the round
// function are the standard ones, in this file, so the module has
// no new dependency. The implementation hashes UTF-8 bytes —
// HashString converts the FString to UTF-8 first, because the
// Python checksum is over canon.encode("utf-8").
//
// Test vectors (FIPS 180-4 — check these first if a hash ever looks
// wrong; they are also in Docs/cpp-pause-savewriter.md):
//   SHA256("")    = e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
//   SHA256("abc") = ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
// The first 16 hex chars of the empty-string hash are "e3b0c44298fc1c14".

#pragma once

#include "CoreMinimal.h"

class ECHO_API FEchoSha256
{
public:
	// SHA-256 of a string, as UTF-8 bytes, returned as 64 lowercase
	// hex chars (the same hexdigest() Python's hashlib gives).
	static FString HashString(const FString& Input);

	// SHA-256 of raw bytes, returned as 64 lowercase hex chars.
	static FString HashBytes(const uint8* Data, int32 Length);

	// The first 16 hex chars of a hash — the short checksum
	// game_state.py _save_checksum keeps.
	static FString ShortHash(const FString& FullHex);
};
