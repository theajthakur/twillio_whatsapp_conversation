def genMessage(msg: dict[str, str]):
    user_name = msg.get("user_name", "there")
    query = msg.get("query", "").strip().lower()

    # Greetings
    if query in ["hi", "hello", "hey", "hii", "namaste"]:
        return f"Hello {user_name}! 👋 Welcome to VijSolar. How can I help you today?"

    # User name
    elif any(x in query for x in [
        "what is my name", "who am i", "my name", "do you know my name"
    ]):
        return f"Your name is {user_name} 😊"

    # Products
    elif "on grid" in query:
        return "We provide on-grid solar systems for homes and businesses."

    elif "off grid" in query:
        return "We provide off-grid solar systems with battery backup."

    elif "hybrid" in query:
        return "Hybrid solar systems combine grid power with battery backup."

    # Pricing
    elif any(x in query for x in ["price", "cost", "quotation", "quote"]):
        return "Pricing depends on your electricity usage. Please share your monthly bill or required system size."

    # Installation
    elif any(x in query for x in ["installation", "install"]):
        return "Yes, VijSolar provides complete installation across India."

    # Maintenance
    elif "maintenance" in query or "service" in query:
        return "Yes, we provide maintenance and after-sales support."

    # EMI
    elif "emi" in query or "finance" in query:
        return "Yes, EMI financing options are available."

    # Contact
    elif any(x in query for x in ["contact", "phone", "call"]):
        return "Please share your phone number and our team will contact you shortly."

    # Thanks
    elif any(x in query for x in ["thanks", "thank you", "thx"]):
        return "You're welcome! 😊"

    # Bye
    elif any(x in query for x in ["bye", "goodbye", "see you"]):
        return "Have a great day! ☀️"
    
    elif any(x in query for x in [
        "bye", "goodbye", "see you", "ok", "okay", "okk", "k", "thanks", "thank you", "thx", "tc", "take care", "good night", "goodnight", "good day"
    ]):
        return f"You're welcome, {user_name}! 😊 If you need any help with solar panels, pricing, or installation, just send me a message. Have a great day! ☀️"

    # Default
    else:
        return (
            "Sorry, I didn't understand that. "
        )