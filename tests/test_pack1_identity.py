"""Pack 1's identity, a standing gate (fix round 1, C1): `vrtools build` (the Saturn courses' set, no option) built from this tree
must give, member for member, the released v0.4.1 set's bytes. The digests below are the sha256 of each member of the three zips
of v0.4.1 as built from main (they agree with the released play set's); they are facts about built files, not game data.

A release that changes pack 1 ON PURPOSE re-pins them here, in the same commit, and names the release in RELEASE. Issue 7 re-pins
the 21 members that Alpine and Pacific Coast on the road arrows' laps change (the program, the data and the polygon ROMs); the
22 others keep v0.4.1's digests. The four collision ROMs (mpr-14898.39 to mpr-14901.42) are pinned with their rounding noise
written as zero (`collision.without_noise`), and with public pull request 13's road-hole and verge fix: built 23 Dec 2026 on macOS (Apple silicon), x86-64 Linux and ARM Linux, all 43
members the same. Any other
difference is a regression of pack 1 (the PS2 courses' set, pack 2, must never move it). Gated like the other build tests: the
arcade set (VR_ROMDIR) and the Saturn disc (VR_SATURN_CUE)."""
import hashlib
import zipfile

import pytest

RELEASE = "v0.7.2"
PINNED = {
    ("vr.zip", "315-5571.bin"): "2d00f5418f20702c34b7e27ca8d47ac197499e010c0ae1f50e414a3025c34ae5",
    ("vr.zip", "315-5572.bin"): "94d582f2efc095acef8fb038e9abd80784fe8785f68916afd8163aa117e43c52",
    ("vr.zip", "315-5573.bin"): "21ab871d2a5440114bac1e8b90dae32025baddc8c19d1bc77797190edf4f352a",
    ("vr.zip", "93c45.bin"): "6fd5b02f29f0454b4e978d77368d02c1a860aa0d057bdc5408b1a6b7d110a5f2",
    ("vr.zip", "epr-14870a.7"): "d71ea3bce3d1a1b7145ac2727feb620b4cde60af28749d8d208f1b529e8bbea0",
    ("vr.zip", "epr-14878a.4"): "edc691ca530458985a1bc339f07f6487f8dc67fd59226882468e1c5cec546e18",
    ("vr.zip", "epr-14879a.5"): "e4821daa3f439c7d1744997a3a5923e892782069460190e8f59a57bdc22de0e7",
    ("vr.zip", "epr-14882.14"): "62f4370773146069888ff14b5c85a996e21c68105a08e8b36c311378f80eab92",
    ("vr.zip", "epr-14883.15"): "b5547c5b01078218c5010d8944425138ca80c3c4f1ebad0ec54233f956284891",
    ("vr.zip", "mpr-14873.32"): "f1d256375ee32ec385c736ca016f4ccd7f21ca75ab974ab9bf6829b5caba957f",
    ("vr.zip", "mpr-14876.4"): "c1dc5eadc2db0ca45a458b27c02f0509fcfc248f3a91bdb078872dd8a37a7437",
    ("vr.zip", "mpr-14880.6"): "bc4c8171749e70c791dbcb47efd6b8d97b9bcad71e55881a666dc84b8f669223",
    ("vr.zip", "mpr-14881.7"): "7f55196730afec2c432058ff102f1e19b326af45a68120c4ad08a2bbb11c8060",
    ("vr.zip", "mpr-14884.8"): "3fca4e4f5eab92507f7bad31241ef537debabd468890d53a7c4ff3cdedadeb60",
    ("vr.zip", "mpr-14885.9"): "a38c8a24a059be19d022f3c10f8d9d9315884edd33f852cc45aa446adab9809c",
    ("vr.zip", "mpr-14886.10"): "27df5443e88bd4c50e17e8af3f3ccb521defa0ffb9d8cc19d2e9d67f416a8d83",
    ("vr.zip", "mpr-14887.11"): "5548910e3eff72a0e49abc0946e45ed77729d60c034cc85620f92b37c6bf410e",
    ("vr.zip", "mpr-14888.12"): "fe6010bfabe270c6a1472e27a1696e788996abf938ed614dde8445f48d4e0c0c",
    ("vr.zip", "mpr-14889.13"): "42b90435bbf36fdbb5cab586dabf716c68540eada90a165dd7a04e260ccb66ca",
    ("vr.zip", "mpr-14890.26"): "ad537a58f9ac5dc8059db780dad078843b85e1314f6558187ad41cdb75d9aa62",
    ("vr.zip", "mpr-14891.27"): "c97b90b2c96de432889c44ff7ad5c02889c73ca5095f7de3bbf4078016435ee4",
    ("vr.zip", "mpr-14892.28"): "24aeb616b19ce420e7c639a25863534a10739e5433d22c0ed4042a65d16f05dd",
    ("vr.zip", "mpr-14893.29"): "4c3307ac246d964c6c793152b303cfe560eba9b4698bd99943ff8d33b3335277",
    ("vr.zip", "mpr-14894.30"): "8ca3c60504b3d215ab04dde3f6f5c877c9c8bada56501f685f16f8fb610165e9",
    ("vr.zip", "mpr-14895.31"): "2243b8e73d84a5d53f8890e1290ba013f8912f49883aa1b2348747e17ab95c50",
    ("vr.zip", "mpr-14896.32"): "8bdfad4817ab9221ce5f5ff136f755ce7ecb113cdbebcd665a319691f79e6f31",
    ("vr.zip", "mpr-14897.33"): "289e39cccff233afbbd996640d7bc648a6113d16e78523af3c17b5de8c56d312",
    ("vr.zip", "mpr-14898.39"): "fea9e2d68ca8e841442c885208b3e6217db7fabfad3360c16b6cd325fa23965c",
    ("vr.zip", "mpr-14899.40"): "342020b66635cd8a0d4eeff333e733456d3d0e79215f5826ba3d1959ec999b7b",
    ("vr.zip", "mpr-14900.41"): "c9cf6aaa209ff231b69a551d2bc98e9f0ff9fdf10247870e2bb0ad7dc44b1875",
    ("vr.zip", "mpr-14901.42"): "81837848bde9420e05ccbd349b5969886b03bd7232a83929a6f7faba7854c88e",
    ("vr.zip", "opr-14744.58"): "a59d05e17f98a5bd2b2eecf5126555fad0128b90adf4a880513d6b8b8745302c",
    ("vr.zip", "opr-14745.59"): "34be268b2e6cfd75d36869e5561745ba574626c691e4bc11f03c4ebd604341ba",
    ("vr.zip", "opr-14746.62"): "f25ed5d145e6197909899a06d024570a20a61d7005dc40f1bd3fb414e1187ed8",
    ("vr.zip", "opr-14747.63"): "db7f76d2406c04a5708d775007b120a76a4c9e93c4655c8e54d9aad0a966ded4",
    ("vr.zip", "opr14742.bin"): "1dc67b5b23eb84ef77526e6589b5ecca3f972401d4c1743110273725ce02827c",
    ("vr.zip", "opr14743.bin"): "4504325a7e106cb12330a491885ebb3661e1870c5e953da2f0d30c9d7bef306b",
    ("vr.zip", "opr14748.bin"): "43314d00b5445552489be09969a9b75d4ccb420fe1e8e7e290d542d5fc424c6e",
    ("model1io.zip", "epr-14869.25"): "fe000e0e7fb85e4fac0dc8f7e477af11a698ac5f8971c66bf0c8d230a6e2749e",
    ("model1io.zip", "epr-14869b.25"): "003ed35c120a37b42e689b527afcad3cf8d96f42760fac2aa83f748e4a1a5a95",
    ("model1io.zip", "epr-14869c.25"): "e4bed0465099b513d9830cd3b4d088d7ade9406d774a7c0ead790fb4ad400e52",
    ("m1comm.zip", "epr-15112.17"): "ae5a67c8b187022d632b367058c43cdee3b871fe1fd7ca6f4e1d2099d368faff",
    ("m1comm.zip", "epr-15624.17"): "2db3f8c92ac7126b1992afeb549ca8eb8bf39032e78e98985598857e68452e08",
}


def test_the_pins_cover_the_three_zips():
    assert len(PINNED) == 43 and sum(z == "vr.zip" for z, _ in PINNED) == 38
    assert {z for z, _ in PINNED} == {"vr.zip", "model1io.zip", "m1comm.zip"}


def test_pack_one_built_from_the_tree_is_the_released_set_byte_for_byte(tmp_path_factory):
    """Its inputs (the original set, the Saturn disc) missing: skips, or FAILS under VR_REQUIRE_REFERENCE_SETS=1
    (tests/reference_sets.py's `missing_input`: a release run cannot pass this gate by skipping it)."""
    from tests.pack_sets import built
    from tests.reference_sets import required_romset_zip, required_saturn_cue
    romset_zip, saturn_cue = required_romset_zip(), required_saturn_cue()
    out = built("saturn", romset_zip, tmp_path_factory, saturn_cue=saturn_cue)      # the session's pack 1 (shared)
    got = {}
    for z in ("vr.zip", "model1io.zip", "m1comm.zip"):
        with zipfile.ZipFile(out / z) as zf:
            got.update({(z, m): hashlib.sha256(zf.read(m)).hexdigest() for m in zf.namelist()})
    assert set(got) == set(PINNED), f"members differ from {RELEASE}'s: {sorted(set(got) ^ set(PINNED))}"
    moved = sorted(f"{z}/{m}" for (z, m), d in got.items() if d != PINNED[z, m])
    assert not moved, f"pack 1 differs from the released {RELEASE} in {moved}"
