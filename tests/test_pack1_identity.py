"""Pack 1's identity, a standing gate (fix round 1, C1): `vrtools build` (the Saturn courses' set, no option) built from this tree
must give, member for member, the released v0.4.1 set's bytes. The digests below are the sha256 of each member of the three zips
of v0.4.1 as built from main (they agree with the released play set's); they are facts about built files, not game data.

A release that changes pack 1 ON PURPOSE re-pins them here, in the same commit, and names the release in RELEASE. Issue 7 re-pins
the 21 members that Alpine and Pacific Coast on the road arrows' laps change (the program, the data and the polygon ROMs); the
22 others keep v0.4.1's digests. Any other
difference is a regression of pack 1 (the PS2 courses' set, pack 2, must never move it). Gated like the other build tests: the
arcade set (VR_ROMDIR) and the Saturn disc (VR_SATURN_CUE)."""
import hashlib
import zipfile

import pytest

RELEASE = "v0.4.1 with issue 7"
PINNED = {
    ("vr.zip", "315-5571.bin"): "2d00f5418f20702c34b7e27ca8d47ac197499e010c0ae1f50e414a3025c34ae5",
    ("vr.zip", "315-5572.bin"): "94d582f2efc095acef8fb038e9abd80784fe8785f68916afd8163aa117e43c52",
    ("vr.zip", "315-5573.bin"): "21ab871d2a5440114bac1e8b90dae32025baddc8c19d1bc77797190edf4f352a",
    ("vr.zip", "93c45.bin"): "6fd5b02f29f0454b4e978d77368d02c1a860aa0d057bdc5408b1a6b7d110a5f2",
    ("vr.zip", "epr-14870a.7"): "d71ea3bce3d1a1b7145ac2727feb620b4cde60af28749d8d208f1b529e8bbea0",
    ("vr.zip", "epr-14878a.4"): "edc691ca530458985a1bc339f07f6487f8dc67fd59226882468e1c5cec546e18",
    ("vr.zip", "epr-14879a.5"): "a3ebcb5b1f5ec2809c7b1b5a39b3c51abd528806c73c939bb0b4e0c971deb730",
    ("vr.zip", "epr-14882.14"): "b3e92077375fb22d6fb4c0001ea09a577dd937eadac9fc8ac58266c143489cbe",
    ("vr.zip", "epr-14883.15"): "13aa81fec21679ae5e993f393dd5d67333dfa67b8c18909fb7f8a169c20d9922",
    ("vr.zip", "mpr-14873.32"): "f1d256375ee32ec385c736ca016f4ccd7f21ca75ab974ab9bf6829b5caba957f",
    ("vr.zip", "mpr-14876.4"): "c1dc5eadc2db0ca45a458b27c02f0509fcfc248f3a91bdb078872dd8a37a7437",
    ("vr.zip", "mpr-14880.6"): "bc4c8171749e70c791dbcb47efd6b8d97b9bcad71e55881a666dc84b8f669223",
    ("vr.zip", "mpr-14881.7"): "7f55196730afec2c432058ff102f1e19b326af45a68120c4ad08a2bbb11c8060",
    ("vr.zip", "mpr-14884.8"): "bad9ccd7a8b5f1f2fc63ecae3d2dff6ee62c08f4a3176753a5b70b5b5943e417",
    ("vr.zip", "mpr-14885.9"): "da861a328a8c33fa64418d871add4310e0afe25278796356a25e7187dbb775cd",
    ("vr.zip", "mpr-14886.10"): "b45e8e6a5303c09dfeca8d5093efad56900a60b64ac6ebb972dc01555151ad13",
    ("vr.zip", "mpr-14887.11"): "a459fe1efd522965e920831094dc2070f210d91b5cef2fefbd2df32a8591282b",
    ("vr.zip", "mpr-14888.12"): "877a8ebc63fe2c4a58603e29ed846d29a5126558181c1e6b3980624ebc136e17",
    ("vr.zip", "mpr-14889.13"): "4d3f65ba5ad9786027b1997143403cfbc718d764d13a9c6c67067bc18e9ce4d3",
    ("vr.zip", "mpr-14890.26"): "3bfbd9e312858d5ef7e3cc7fb991bbcfcfacb3d3c1fd5020d717227086a7656c",
    ("vr.zip", "mpr-14891.27"): "a3cf2b9743878595c0f2aff567bd45ef215ef3755075a5cbf5ce468a94fc9fda",
    ("vr.zip", "mpr-14892.28"): "24aeb616b19ce420e7c639a25863534a10739e5433d22c0ed4042a65d16f05dd",
    ("vr.zip", "mpr-14893.29"): "4c3307ac246d964c6c793152b303cfe560eba9b4698bd99943ff8d33b3335277",
    ("vr.zip", "mpr-14894.30"): "060495ca144e297d3a06162b9cdf62173a96d77d2b25eab7c8417446c124fca3",
    ("vr.zip", "mpr-14895.31"): "585d1cb210489beac984e53bf52dec648fe453ad8999be97eb5ff2ffcc36b650",
    ("vr.zip", "mpr-14896.32"): "88bca826efaa02129ed48e986294dbc4c3663ae76c4055a848bc8aee048246cb",
    ("vr.zip", "mpr-14897.33"): "8ef7842e17a6739bb9049bc46deb7316ddf9eabc3938fc2ea1ecea12219d7924",
    ("vr.zip", "mpr-14898.39"): "514267e30b05d967b63a10a92a644e7b7d70b5cd6e2fccf6b3d1580176f214cf",
    ("vr.zip", "mpr-14899.40"): "649fd708c11f44732d67324f5bf72b520b0f62980834bdb4acb0826b14d886ca",
    ("vr.zip", "mpr-14900.41"): "0e7e6c260acdc0e3f8c7c61170daa43ac7af18168e6caa3af3d572639075929c",
    ("vr.zip", "mpr-14901.42"): "4d0eaeae76bb88a8eead0028baae949041294637b4199774372f2d0c1722ea4f",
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
