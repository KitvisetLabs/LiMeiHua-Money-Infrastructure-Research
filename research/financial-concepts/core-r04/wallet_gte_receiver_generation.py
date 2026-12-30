"""Third synthetic receiver expectation; no trusted monotonic source claimed."""
from wallet_gte_generation_anchor import read_anchor
from wallet_gte_local_generation import capture_generation,validate_generation
def validate_receiver(pair,anchor,receiver_generation,expected_envelope):
    if type(receiver_generation) is not int or receiver_generation<1 or read_anchor(anchor)!=receiver_generation:
        return validate_generation(None,receiver_generation,expected_envelope)
    return validate_generation(capture_generation(pair),receiver_generation,expected_envelope)
