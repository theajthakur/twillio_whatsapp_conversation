from fastapi import FastAPI, Request
from fastapi.responses import Response
from twilio.twiml.messaging_response import MessagingResponse

app = FastAPI()

@app.post("/webhook/whatsapp")
async def whatsapp_webhook(request: Request):
    form = await request.form()

    incoming_message = form.get("Body")
    sender = form.get("From")

    print(f"Message from {sender}: {incoming_message}")

    # Your business logic
    if incoming_message.lower() == "hi":
        reply = "Hello! How can I help you?"
    elif incoming_message.lower() == "price":
        reply = "Our plans start at $10/month."
    else:
        reply = f"You said: {incoming_message}"

    twiml = MessagingResponse()
    twiml.message(reply)

    return Response(
        content=str(twiml),
        media_type="application/xml"
    )

@app.post("/webhook/whatsapp/status")
async def status(request: Request):
    form = await request.form()

    print(form["MessageSid"])
    print(form["MessageStatus"])

    return "OK"