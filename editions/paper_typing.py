"""Version-bound claim review types; file fidelity is never mathematical support."""
from __future__ import annotations

from enum import Enum
from collections import deque
from fractions import Fraction
import hashlib
import json
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, computed_field, model_validator


class FrozenRecord(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class ArtifactFormat(str, Enum):
    MARKDOWN = "markdown"
    LATEX = "latex"
    PDF = "pdf"
    TEXT = "text"
    LEAN = "lean4"


class ReviewStatus(str, Enum):
    SUPPORTED = "supported"
    REFUTED = "refuted"
    UNRESOLVED = "unresolved"
    UNREVIEWED = "unreviewed"
    STALE = "stale"


class FailureReason(str, Enum):
    SIGN_DRIFT = "sign_drift"
    FORMULA_STRUCTURE_DRIFT = "formula_structure_drift"
    MISSING_HYPOTHESIS = "missing_hypothesis"
    INVALID_INFERENCE = "invalid_inference"
    ARITHMETIC_ERROR = "arithmetic_error"
    UNSUPPORTED_CITATION = "unsupported_citation"
    EMPIRICAL_MISMATCH = "empirical_mismatch"
    PROOF_SCOPE_MISMATCH = "proof_scope_mismatch"
    EXTRACTION_UNRESOLVED = "extraction_unresolved"
    DEPENDENCY_UNRESOLVED = "dependency_unresolved"


class PaperArtifact(FrozenRecord):
    paper_id: UUID
    edition_id: UUID
    format: ArtifactFormat
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    media_type: str = Field(min_length=1)
    source_artifact_sha256: str | None = Field(default=None, pattern=r"^[0-9a-f]{64}$")


class TypedClaim(FrozenRecord):
    claim_id: UUID
    statement: str = Field(min_length=1)
    kind: Literal["theorem", "definition", "empirical", "example", "contract", "conjecture"]
    domain: str = Field(min_length=1)
    assumptions: tuple[str, ...] = ()
    depends_on: tuple[UUID, ...] = ()
    critical: bool = False

    @computed_field
    @property
    def content_sha256(self) -> str:
        payload = {"statement": self.statement, "kind": self.kind, "domain": self.domain,
                   "assumptions": self.assumptions, "depends_on": [str(x) for x in self.depends_on]}
        return hashlib.sha256(json.dumps(payload, ensure_ascii=False, sort_keys=True,
                                         separators=(",", ":")).encode()).hexdigest()


class ReviewEvidence(FrozenRecord):
    locator: str = Field(min_length=1)
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    method: Literal["written_proof_review", "lean_kernel", "counterexample", "experiment", "citation_review", "finite_test"]
    scope: str = Field(min_length=1)


class ClaimReview(FrozenRecord):
    claim_id: UUID
    claim_content_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    reviewer: str = Field(min_length=1)
    status: ReviewStatus
    evidence: tuple[ReviewEvidence, ...] = ()
    reasons: tuple[FailureReason, ...] = ()
    explanation: str = Field(min_length=1)

    @model_validator(mode="after")
    def evidence_required(self):
        if self.status in (ReviewStatus.UNREVIEWED, ReviewStatus.STALE):
            raise ValueError("Unreviewed and stale are derived inventory states")
        if self.status in (ReviewStatus.SUPPORTED, ReviewStatus.REFUTED) and not self.evidence:
            raise ValueError("Decisive review needs content-bound evidence")
        if self.status is ReviewStatus.REFUTED and not self.reasons:
            raise ValueError("A refutation needs a typed reason")
        return self


def review_summary(claims: tuple[TypedClaim, ...], reviews: tuple[ClaimReview, ...]) -> dict:
    """Equal-weight summary over an explicit claim inventory, with stale evidence withheld."""
    by_id = {claim.claim_id: claim for claim in claims}
    if len(by_id) != len(claims):
        raise ValueError("Duplicate claim identity would inflate the denominator")
    review_by_id = {review.claim_id: review for review in reviews}
    if len(review_by_id) != len(reviews) or review_by_id.keys() - by_id.keys():
        raise ValueError("Conflicting, duplicate, or out-of-inventory review")
    for claim in claims:
        if set(claim.depends_on) - by_id.keys():
            raise ValueError("Dependencies must be represented in the declared inventory")
    statuses = {}
    for identity, claim in by_id.items():
        review = review_by_id.get(identity)
        statuses[identity] = (ReviewStatus.UNREVIEWED if review is None else
                             ReviewStatus.STALE if review.claim_content_sha256 != claim.content_sha256 else review.status)
    counts = {status.value: sum(value is status for value in statuses.values()) for status in ReviewStatus}
    n = len(claims)
    # Resolve dependencies in linear time without recursion on large inventories.
    # Cycles and their dependants never enter the grounded set.
    pending = {c.claim_id: len(set(c.depends_on)) for c in claims}
    dependants = {identity: [] for identity in by_id}
    for claim in claims:
        for dependency in set(claim.depends_on):
            dependants[dependency].append(claim.claim_id)
    queue = deque(identity for identity in by_id
                  if pending[identity] == 0 and statuses[identity] is ReviewStatus.SUPPORTED)
    grounded = set()
    while queue:
        identity = queue.popleft()
        grounded.add(identity)
        for dependant in dependants[identity]:
            pending[dependant] -= 1
            if pending[dependant] == 0 and statuses[dependant] is ReviewStatus.SUPPORTED:
                queue.append(dependant)
    blocked = [str(c.claim_id) for c in claims if c.critical and c.claim_id not in grounded]
    return {"denominator": n, "weighting": "one_per_declared_claim", "counts": counts,
            "supported_fraction": str(Fraction(counts["supported"], n)) if n else None,
            "refuted_fraction": str(Fraction(counts["refuted"], n)) if n else None,
            "critical_blockers": blocked, "probability_paper_is_true": None,
            "scope": "Recorded reviews of this inventory; completeness and verifier soundness are separate obligations."}
