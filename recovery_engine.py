def get_recovery_action(failure_reason, probability, attempt_number):

    if failure_reason == "INSUFFICIENT_FUNDS":
        if probability >= 0.60:
            return "Recommend UPI or another payment method"
        else:
            return "Schedule a reminder for later"

    elif failure_reason == "NETWORK_ERROR":
        if probability >= 0.70:
            return "Ask customer to retry after a few minutes"
        else:
            return "Schedule a follow-up"

    elif failure_reason == "TIMEOUT":
        if probability >= 0.70:
            return "Retry payment"
        else:
            return "Recommend another payment method"

    elif failure_reason == "CARD_DECLINED":
        return "Recommend UPI or another card"

    elif failure_reason == "AUTHENTICATION_FAILED":
        return "Ask customer to retry authentication"

    else:
        return "Schedule a follow-up"


def get_follow_up_time(probability, attempt_number):

    if probability >= 0.80:
        return "10 minutes"

    elif probability >= 0.60:
        return "30 minutes"

    elif attempt_number >= 2:
        return "24 hours"

    else:
        return "2 hours"