from fastapi import APIRouter, UploadFile, File, HTTPException, Form

from input.voice_input import process_audio
from core.conversation_engine import generate_reply
from services.websocket_manager import websocket_manager


router = APIRouter(
    prefix="/api/voice",
    tags=["MADDY Voice"]
)


@router.get("/status")
def voice_status():

    return {
        "success": True,
        "robot": "MADDY",
        "voice_input": "ready",
        "speech_recognition": "faster-whisper",
        "ai": "ready"
    }


@router.post("/transcribe")
async def transcribe_voice(
    audio: UploadFile = File(...),
    language: str = Form(default=None)
):

    try:
        filename = audio.filename or "recording.wav"
        audio_data = await audio.read()

        result = process_audio(
            audio_data=audio_data,
            filename=filename,
            language=language
        )

        return {
            "success": True,
            "robot": "MADDY",
            **result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="MADDY voice recognition failed."
        )

    finally:
        await audio.close()


@router.post("/ask")
async def ask_maddy(
    audio: UploadFile = File(...),
    language: str = Form(default=None),
    session_id: str = Form(default="local-user")
):

    try:

        filename = audio.filename or "recording.wav"
        audio_data = await audio.read()

        transcription = process_audio(
            audio_data=audio_data,
            filename=filename,
            language=language
        )

        user_message = transcription["text"].strip()

        if not user_message:
            raise HTTPException(
                status_code=400,
                detail="MADDY could not understand the voice."
            )

        reply = generate_reply(
            message=user_message,
            session_id=session_id
        )

        sent = await websocket_manager.send_to_robot({
            "type": "ai_response",
            "question": user_message,
            "reply": reply
        })

        return {
            "success": True,
            "robot": "MADDY",
            "transcription": user_message,
            "language": transcription["language"],
            "reply": reply,
            "robot_connected": sent
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="MADDY voice assistant failed."
        )

    finally:
        await audio.close()