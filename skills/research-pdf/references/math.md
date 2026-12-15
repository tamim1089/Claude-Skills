# Math in the document

The reader should be able to check every equation with a pencil. Results shown without their derivation read as "trust me".

## The pattern for every construction

1. **Define** the objects once, in the notation used everywhere after that. Pick multiplicative or additive group notation for the whole document.
2. **Construct:** what is computed and by whom.
3. **Substitute** to show it verifies: "This holds because w·g₂^e = g₂^{x+e}, so …".
4. **Soundness in one line:** why a cheater fails. Usually "two answers to two challenges give the secret" (extraction).
5. **Privacy in one line:** why the verifier learns nothing more. Usually "the transcript has the same distribution whichever secret was used".
6. **Cost as measured:** time, size, hardware, parameters.
7. **How I reached it,** when the step was not obvious: what was wrong with the previous idea, and what observation led to this one.

## Reusable explanations

- **Schnorr proof:** to prove knowledge of a with y = g^a, send t = g^ã, get challenge c, answer z = ã + c·a; the verifier checks g^z = t·y^c. Two answers to two challenges for the same t give a = (z − z′)/(c − c′), so a passing prover knows a.
- **OR-proof (Cramer–Damgård–Schoenmakers):** a Schnorr transcript can be faked by picking the challenge and the answer first and solving for the announcement. The prover fakes all branches but one; the branch challenges must add up to the hash challenge, which is fixed only after the announcements are sent, so at least one branch must be real. Real and faked branches have the same distribution, so the verifier cannot tell which is real.
- **Linking a commitment to a signed attribute:** reuse the credential proof's blinding for the attribute in a Schnorr proof on the commitment under the same challenge. The verifier checks g^{m̂}h^{ρ̂} = T·C^c.
- **Inequality (id ≠ r):** prove knowledge of a, b with g = (C·g^{−r})^a·h^b. It is possible with a = (id − r)^{−1}; if id = r it would give a discrete logarithm between g and h.

## Security wording without overclaiming

- Without a formal proof, write "a cheater must … because …" and "the verifier learns only …", not "provably secure".
- With a formal proof, name the assumptions and the model (for example, q-SDH and discrete log in the random oracle model), and point to where the proof is.
- **Name the attack each check prevents, and show it with a test** where possible. For example, the borrowed-witness attack passes the unbound proof and fails the bound one.

## Notation hygiene

- Do not reuse a letter for two things. If u is a device identity, the threshold mask is δ, not u.
- Put equations the text refers to back in numbered displays (`\label{eq:...}`, `\eqref`).
- Put every derivation that matters in `derivations.txt` as a verbatim LaTeX fragment, so edits cannot silently drop it.
