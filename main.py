from fastapi import FastAPI, Request
from fastapi.responses import Response
from twilio.twiml.messaging_response import MessagingResponse
from dotenv import load_dotenv
load_dotenv()

from ai_message import genMessage


app = FastAPI()

@app.post("/webhook/whatsapp")
async def whatsapp_webhook(request: Request):
    form = await request.form()

    incoming_message = form.get("Body")
    query={
        "user_name":form.get("ProfileName"),
        "query":incoming_message
    }
    sender = form.get("From")

    reply="Not supported!"


    print(f"Message from {sender}: {incoming_message}")

    if form.get("MessageType")=="text":
        reply = genMessage(query)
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