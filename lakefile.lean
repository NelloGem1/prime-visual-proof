import Lake
open Lake DSL

package «prime-visual-proof» where
  leanOptions := #[]

@[default_target]
lean_lib PrimeVisualProof where
  srcDir := "src"
