def generate_message(
    customer_name,
    amount,
    failure_reason,
    recommended_action
):

    if failure_reason == "NETWORK_ERROR":

        return (
            f"Hi {customer_name}! Your payment of ₹{amount:,.0f} "
            f"couldn't be completed because of a temporary network issue. "
            f"We recommend that you try the payment again in a few minutes."
        )

    elif failure_reason == "INSUFFICIENT_FUNDS":

        return (
            f"Hi {customer_name}! Your payment of ₹{amount:,.0f} "
            f"couldn't be completed due to insufficient funds. "
            f"You can try another payment method to complete your purchase."
        )

    elif failure_reason == "CARD_DECLINED":

        return (
            f"Hi {customer_name}! Your ₹{amount:,.0f} payment was declined. "
            f"Please try another card or use UPI to complete your payment."
        )

    elif failure_reason == "TIMEOUT":

        return (
            f"Hi {customer_name}! Your ₹{amount:,.0f} payment timed out "
            f"before it could be completed. Please try again."
        )

    elif failure_reason == "AUTHENTICATION_FAILED":

        return (
            f"Hi {customer_name}! We couldn't complete your ₹{amount:,.0f} "
            f"payment because authentication was unsuccessful. "
            f"Please try again and complete the authentication step."
        )

    else:

        return (
            f"Hi {customer_name}! We couldn't complete your "
            f"₹{amount:,.0f} payment. Please try again using another "
            f"payment method."
        )