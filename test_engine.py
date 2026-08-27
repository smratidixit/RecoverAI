from recovery_engine import get_recovery_action, get_follow_up_time

failure_reason = "NETWORK_ERROR"
probability = 0.84
attempt_number = 1

action = get_recovery_action(
    failure_reason,
    probability,
    attempt_number
)

follow_up = get_follow_up_time(
    probability,
    attempt_number
)

print("\n===== RecoverAI Recovery Strategy =====")

print(f"Recovery Probability: {probability * 100:.0f}%")
print(f"Recommended Action: {action}")
print(f"Follow-up: {follow_up}")