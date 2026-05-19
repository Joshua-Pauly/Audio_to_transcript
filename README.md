# Audio_to_transcript
<h2>Summary</h2>
Records system audio (loopback) to a WAV file and transcribes it using OpenAI Whisper locally.

<h2>Features</h2>


- <b>Record system audio (loopback) using soundcard.</b>
- <b>Save recording to a WAV file using soundfile.</b>
- <b>Transcribe recording with local Whisper model (whisper library).</b>
- <b>Writes transcript to a text file.</b>

<h2>How it works</h2>
<br>1. record_system_audio() prompts to press Enter to start, then starts a background thread waiting for another Enter to stop recording.
<br>2. The recorder uses soundcard.get_microphone(..., include_loopback=True) with the default speaker to capture system audio loopback.
<br>3. Recorded blocks are accumulated and saved as 16-bit PCM WAV via soundfile.
<br>4. transcribe_with_whisper() loads the chosen Whisper model and transcribes the saved WAV file.
<br>5. The transcript is printed and saved to the configured .txt path.
