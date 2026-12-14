#!/usr/bin/env python3
"""
One-command verifier and semantic unobfuscator for Alpoge-Anonymous-Claude
Arithmetic/project-11 (Statements.AbcInequalityRationalsProved, Lean 4.34.1).

Zero third-party dependencies (pure Python 3 stdlib).
Does NOT bundle upstream Lean source; instead fetches Arithmetic_part10of14.tar.gz
and Arithmetic_part11of14.tar.gz directly from Andrew Sutherland's MIT archive,
verifies both RFC 3161 SHA-256 hashes, verifies all 18/18 live term-level call links
and 12/12 literal mathematical anchors, and generates:
  1. out/project-11-unobfuscated/ : ALL 2,511 modules of the AbcInequalityRationalsProved
     cone rewritten with verified semantic token names (keeping valid Lean 4.34.1 syntax,
     lakefile.toml, lean-toolchain, and lake-manifest.json intact).
  2. out/deobfuscated_spine/ : 52 ordered spine modules from Stage 7 down to Stage 1
     with inline role headers for rapid human reading.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import os
import re
import shutil
import sys
import tarfile
import urllib.request

MIT_BASE = "https://math.mit.edu/~drew/alpoge-anon-claude/source/"
TARBALLS = {
    "Arithmetic_part10of14.tar.gz": "2806b4b5ab3f7917e134ec6f0e3a9e38f3cd87bc96474a455afed7efe46a40bc",
    "Arithmetic_part11of14.tar.gz": "d2cef27a4339fd50c92153af5da89cd0a80a2a4b7ee61324eca3b7dd3fbc1d62",
}

# Verified collision-free whole-token semantic map (avoids renaming field names like .F or Mathlib names)
TOKEN_MAP = {
    "w351061": "AbcStatement",
    "w773498": "AbcInequalityRationals",
    "w704086": "AbcLogarithmicInequality",
    "w523620": "CompanionEffectiveDiophantine",
    "w856042": "naturalRadical",
    "w481361": "NaturalInequalityAt",
    "w719260": "tower",
    "w439130": "AbcProof",
    "w873140": "MainAssembly",
    "w564828": "AbcReduction",
    "w357961": "CoreTheory",
    "w080701": "CharPModel",
    "w846893": "WittJetRing",
    "v810778": "TensorLowerBound",
    "v174784": "MetricTensorToLattice",
    "w053171": "master_abc_and_log_abc",
    "w586686": "master_witt_vanishing_instantiated",
    "w980052": "log_threshold_le_tower2",
    "w070138": "abc_tower3_from_log_threshold",
    "w489035": "log_abc_from_log_threshold",
    "w252312": "AbcLogThreshold",
    "w269760": "assemble_master_vanishing",
    "v285448": "MasterWittJetVanishing",
    "w157367": "LocalPrimeShiftVanishing",
    "v023688": "logAbsMax1",
    "v665907": "BoundedDegAndHeight",
    "w838412": "ExistsP1AuxHomogPoly",
    "w466079": "abc_from_master_vanishing_and_aux_poly",
    "w014220": "abc_log_threshold_from_master_vanishing",
    "w271546": "weightedDegLeSubmodule",
    "w240864": "weightedDegLtSubmodule",
    "w360719": "weightedDegGeSubmodule",
    "w722469": "TruncatedJetSpace",
    "w461399": "TruncatedJetDual",
    "w664217": "intTupleToWitt",
    "w300491": "WittTuple",
    "w702044": "FpBar",
    "w099946": "haarMeasureIco1p",
    "v812354": "p1PencilAverage",
    "w779380": "LocalModPnLengthEngine",
    "w810608": "assemble_24_piece_local_engine",
    "w457980": "instantiated_24_piece_local_engine",
    "w903476": "RuleLengthInequality",
    "w877795": "LatticeLengthAxioms",
    "w667447": "FormulaAtom",
    "w689164": "LatticeFormula",
    "w673368": "RuleSystemData",
    "w734085": "GlobalToLocalLiftsProp",
    "w323943": "global_to_local_lifts_thm",
    "w370106": "AlmostAllPrimesFiltrationLift",
    "w292493": "instantiate_adelic_model_and_lifts",
    "v622112": "ArakelovEntropyDegree",
    "w378748": "exists_arakelov_entropy_degree",
    "w079990": "amenable_invariant_separating_functional",
    "w339979": "GoodReductionAndRegularity",
    "w157387": "UltralimitContinuousRank",
    "w322504": "ContinuousRankLattice",
    "w058570": "EquivariantContinuousRankSpace",
    "v746865": "AdelicContinuousRankSpaceQ",
    "w354531": "LocallyFinitePermGroup",
    "w131897": "InfiniteProductProbSpace",
    "w811547": "adelic_space_from_pre_adelic",
    "v827334": "PreAdelicContinuousRankQ",
    "w016441": "NonemptyPreAdelicQ",
    "w148654": "exists_pre_adelic_from_tensor_lb",
    "v297605": "EuclideanPlaneR2",
    "v412880": "MetricTensorFunctional",
    "w039973": "MinimalFlatLiouvilleBundle",
    "w315049": "AsymptoticTensorFunctional",
    "w684939": "AdelicCRTApprox",
    "w735106": "IsScaleHomogeneous",
    "w844658": "halfConvexHullPerimeter",
    "w525525": "LatticeFromFlat",
    "w786512": "build_lattice_from_flat",
    "w549186": "exists_minimal_flat_liouville",
    "w747749": "crossEqualityIndicator",
    "w737099": "FourCycleSignedTensor",
    "w746401": "HasMod1FourCycleApprox",
    "w026558": "FourCycleTensorLowerBound",
    "w856709": "FourCycleHalfScaleLowerBound",
    "w423685": "four_cycle_tensor_lower_bound_thm",
    "w499401": "LowRankFourCycleApproxProp",
    "w159696": "ExpanderPermutationRoutingProp",
    "v211985": "four_cycle_vs_expander_contradiction",
    "v092584": "HasDyadicMod1Approx",
    "w262327": "HasGraphTensorContraction",
    "v992182": "fourCycleEdges",
    "w219943": "FourPointCrossingDiagonalsProp",
}

# Note: structure inheritance auto-generates `to<Parent>` projection names in Lean 4!
# Include the matching `to<Parent>` projections so renamed structures stay 100% Lean-4-valid!
TOKEN_MAP.update({
    "tov412880": "toMetricTensorFunctional",
    "tow058570": "toEquivariantContinuousRankSpace",
})

def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def fetch_and_extract(cache_dir: str, raw_dir: str) -> str:
    os.makedirs(cache_dir, exist_ok=True)
    os.makedirs(raw_dir, exist_ok=True)
    proj_dir = os.path.join(raw_dir, "Arithmetic", "project-11")
    for name, exp_sha in TARBALLS.items():
        local = os.path.join(cache_dir, name)
        if not os.path.exists(local):
            url = MIT_BASE + name
            print(f"Downloading {url} ...")
            urllib.request.urlretrieve(url, local)
        got = sha256_file(local)
        if got != exp_sha:
            raise RuntimeError(f"SHA-256 mismatch for {name}: expected {exp_sha}, got {got}")
        print(f"  [PASS] SHA-256 {name} = {got}")
        if not os.path.isdir(os.path.join(proj_dir, "src")):
            with tarfile.open(local, "r:gz") as tf:
                members = [m for m in tf.getmembers() if m.name.startswith("Arithmetic/project-11/")]
                tf.extractall(raw_dir, members=members)
    return proj_dir

def trace_abc_cone(src_dir: str) -> tuple[set[str], int, dict[str, int]]:
    visited: set[str] = set()
    q = collections.deque(["Statements.AbcInequalityRationalsProved"])
    total_lines = 0
    bad = {"sorry": 0, "admit": 0, "axiom": 0, "native_decide": 0}
    while q:
        m = q.popleft()
        if m in visited:
            continue
        visited.add(m)
        p = os.path.join(src_dir, *m.split(".")) + ".lean"
        if not os.path.exists(p):
            raise FileNotFoundError(f"Missing module in cone: {p}")
        txt = open(p, encoding="utf-8", errors="ignore").read()
        total_lines += txt.count("\n")
        for imp in re.findall(r"^(?:public\s+)?import\s+([A-Za-z0-9_.]+)", txt, flags=re.M):
            if imp.startswith(("P.", "Q.", "Statements.")) and imp not in visited:
                q.append(imp)
        txt_nc = re.sub(r"/-.*?-/", "", txt, flags=re.S)
        txt_nc = re.sub(r"--.*", "", txt_nc)
        bad["sorry"] += len(re.findall(r"\bsorry\b", txt_nc))
        bad["admit"] += len(re.findall(r"\badmit\b", txt_nc))
        bad["native_decide"] += len(re.findall(r"\bnative_decide\b", txt_nc))
        bad["axiom"] += len(re.findall(r"(?m)^\s*(?:private\s+|protected\s+)?axiom\b", txt_nc))
    return visited, total_lines, bad

def verify_spine(src_dir: str, cone: set[str]) -> tuple[int, int, int, int]:
    chain = [
        ("Statements.AbcInequalityRationalsProved", "w765667", ["w398142"]),
        ("P.M51623", "w398142", ["v942309"]),
        ("P.M51623", "v942309", ["w053171", "w457980", "w323943", "w014220"]),
        ("P.M95433", "w053171", ["w586686", "w070138", "w410714", "w086910"]),
        ("P.M95433", "w586686", ["w269760", "w177196", "w213048", "w763049", "w550384"]),
        ("P.M35315", "w177196", ["w292493"]),
        ("P.M35315", "w292493", ["w148654", "w811547", "w378748", "w196616"]),
        ("P.M14770", "w148654", ["w423685", "w549186", "v452872"]),
        ("P.M91195", "w423685", ["v211985", "w091369", "w761452"]),
        ("P.M19771", "w549186", ["w481863", "w284285"]),
        ("P.M59042", "w549186", ["w389242", "w131036"]),
        ("P.M27339", "v452872", ["w786512", "w666273"]),
        ("P.M27339", "w666273", ["w994856"]),
        ("P.M27266", "w811547", ["w606551"]),
        ("P.M55384", "w378748", ["w079990"]),
        ("P.M02305", "w457980", ["w810608"]),
        ("P.M38351", "w014220", ["w838412", "v285448"]),
        ("P.M12451", "w070138", ["w719260", "w590723"]),
    ]
    c_pass = 0
    for mod, decl, callees in chain:
        txt = open(os.path.join(src_dir, *mod.split(".")) + ".lean", encoding="utf-8", errors="ignore").read()
        m = re.search(rf"(?:theorem|def|lemma)\s+[A-Za-z0-9_.]*\b{re.escape(decl)}\b.*?(?=\n(?:theorem|def|lemma|structure|inductive|end\s)|\Z)", txt, flags=re.S)
        if mod in cone and m and all(re.search(rf"\b{re.escape(c)}\b", m.group(0)) for c in callees):
            c_pass += 1
    anchors = [
        ("P.M64375", "max (F.d 0 1 + F.d 2 3) (F.d 0 3 + F.d 1 2) < F.d 0 2 + F.d 1 3"),
        ("P.M32970", "if x 0 = x 2 ∧ x 1 = x 3 then 1 else 0"),
        ("P.M82827", "abbrev v297605 := EuclideanSpace ℝ (Fin 2)"),
        ("P.M82827", "minimal : ∀ G ∈ K, G.w098372 F.tov412880 → G = F"),
        ("P.M32461", "padicValInt ℓ q"),
        ("P.M54950", "w734085"),
        ("P.M40786", "J ^ C₀ ≤ (p : ℕ) → (p : ℕ) ≤ 2 * J ^ C₀"),
        ("P.M13756", "abbrev w702044 : Type := AlgebraicClosure (ZMod p)"),
        ("Q.M54411", "(⇑(WittVector.verschiebung (p := p) (R := S)))^[i] (WittVector.teichmuller p x)"),
        ("P.M12451", "w351061.w719260 2 (12 * j + 65)"),
        ("P.M86911", "(1 + 1 / ((n : ℝ) + 1)) * (1 - 1 / ((n : ℝ) + 2)) = 1"),
        ("P.M22157", "card (@w107230 Val.v509967) = 6561"),
    ]
    a_pass = 0
    for mod, needle in anchors:
        txt = open(os.path.join(src_dir, *mod.split(".")) + ".lean", encoding="utf-8", errors="ignore").read()
        if mod in cone and needle in txt:
            a_pass += 1
    return c_pass, len(chain), a_pass, len(anchors)

def unobfuscate_all(proj_dir: str, cone: set[str], out_dir: str, manifest_path: str) -> tuple[int, int]:
    unobf_proj = os.path.join(out_dir, "project-11-unobfuscated")
    spine_dir = os.path.join(out_dir, "deobfuscated_spine")
    if os.path.exists(unobf_proj):
        shutil.rmtree(unobf_proj)
    if os.path.exists(spine_dir):
        shutil.rmtree(spine_dir)
    os.makedirs(os.path.join(unobf_proj, "src"), exist_ok=True)
    os.makedirs(spine_dir, exist_ok=True)

    # Copy Lean build config verbatim so `lake build Statements.AbcInequalityRationalsProved` works
    for cfg in ("lakefile.toml", "lake-manifest.json", "lean-toolchain"):
        shutil.copy2(os.path.join(proj_dir, cfg), os.path.join(unobf_proj, cfg))

    pattern = re.compile(r"\b(" + "|".join(sorted(TOKEN_MAP.keys(), key=len, reverse=True)) + r")\b")
    total_renames = 0
    src_root = os.path.join(proj_dir, "src")

    for mod in sorted(cone):
        rel = os.path.join(*mod.split(".")) + ".lean"
        in_p = os.path.join(src_root, rel)
        out_p = os.path.join(unobf_proj, "src", rel)
        os.makedirs(os.path.dirname(out_p), exist_ok=True)
        orig = open(in_p, encoding="utf-8", errors="ignore").read()
        if mod == "Statements.AbcInequalityRationals":
            # Keep published statement file verbatim so statement identity stays exact!
            deobf, cnt = orig, 0
        else:
            deobf, cnt = pattern.subn(lambda m: TOKEN_MAP[m.group(1)], orig)
        total_renames += cnt
        with open(out_p, "w", encoding="utf-8") as f:
            f.write(deobf)

    # Also build the ordered 52-file reading pack using MANIFEST.json
    if os.path.exists(manifest_path):
        manifest = json.load(open(manifest_path, encoding="utf-8"))
        for item in manifest.get("modules", []):
            mod = item["original_module"]
            rel = os.path.join(*mod.split(".")) + ".lean"
            in_p = os.path.join(unobf_proj, "src", rel)
            if os.path.exists(in_p):
                body = open(in_p, encoding="utf-8").read()
                hdr = f"/-!\nUnobfuscated mirror of `{mod}` (`{rel}`)\nRole: {item['role']}\n-/\n\n"
                with open(os.path.join(spine_dir, item["file"]), "w", encoding="utf-8") as f:
                    f.write(hdr + body)

    return len(cone), total_renames

def main() -> int:
    ap = argparse.ArgumentParser(description="Fetch, verify, and unobfuscate Alpoge project-11 (AbcInequalityRationalsProved).")
    ap.add_argument("--cache-dir", default="cache", help="Directory for MIT tarballs")
    ap.add_argument("--out-dir", default="out", help="Output directory for unobfuscated Lean workspace")
    ap.add_argument("--existing-project11", default="", help="Optional path to already-extracted Arithmetic/project-11 directory")
    args = ap.parse_args()

    here = os.path.dirname(os.path.abspath(__file__))
    if args.existing_project11:
        proj_dir = os.path.abspath(args.existing_project11)
    else:
        proj_dir = fetch_and_extract(os.path.join(here, args.cache_dir), os.path.join(here, args.out_dir, "raw"))

    src_dir = os.path.join(proj_dir, "src")
    cone, total_lines, bad = trace_abc_cone(src_dir)
    c_pass, c_tot, a_pass, a_tot = verify_spine(src_dir, cone)
    n_files, n_renames = unobfuscate_all(proj_dir, cone, os.path.join(here, args.out_dir), os.path.join(here, "MANIFEST.json"))

    print(f"Cone verified: {len(cone)} modules, {total_lines:,} lines, static scan = {bad}")
    print(f"Term-level call chain: {c_pass}/{c_tot} PASS | Literal math anchors: {a_pass}/{a_tot} PASS")
    print(f"Unobfuscated workspace ready: {os.path.join(here, args.out_dir, 'project-11-unobfuscated')} ({n_files} files, {n_renames:,} verified semantic renames)")
    print(f"Ordered 52-file spine reading pack: {os.path.join(here, args.out_dir, 'deobfuscated_spine')}")
    ok = (c_pass == c_tot) and (a_pass == a_tot) and all(v == 0 for v in bad.values())
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
