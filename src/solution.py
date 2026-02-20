## Student Name:
## Student ID: 

"""
Stub file for the is allocation feasible exercise.

Implement the function `is_allocation_feasible` to  Determine whether a set of resource requests can be satisfied 
given limited capacities. Take int account any possible constraints. See the lab handout
for full requirements.
"""
    
from typing import Dict, List, Union

Number = Union[int, float]


def is_allocation_feasible(
    resources: Dict[str, Number],
    requests: List[Dict[str, Number]]
) -> bool:
    """
    Determine whether a set of resource requests can be satisfied given limited capacities.

    Feasible means: for every resource, the sum of all requested amounts does not exceed
    the available capacity, and all capacities/requests are valid (non-negative, numeric,
    and requests do not reference unknown resources).

    Args:
        resources: Mapping from resource name to total available capacity (non-negative).
        requests: List of requests; each request maps resource name to amount required (non-negative).

    Returns:
        True if the allocation is feasible, False otherwise.
    """
    # Basic validation of resources
    for rname, cap in resources.items():
        if not isinstance(rname, str):
            return False
        if not isinstance(cap, (int, float)):
            return False
        if cap < 0:
            return False

    totals: Dict[str, float] = {r: 0.0 for r in resources}

    # Validate and accumulate requests
    for req in requests:
        if not isinstance(req, dict):
            return False

        for rname, amount in req.items():
            # Unknown resource requested => infeasible
            if rname not in resources:
                return False

            if not isinstance(amount, (int, float)):
                return False
            if amount < 0:
                return False

            totals[rname] += float(amount)

            # Early exit if we exceed capacity
            if totals[rname] > float(resources[rname]):
                return False

    return True