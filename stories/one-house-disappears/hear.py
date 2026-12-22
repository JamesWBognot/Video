import sys; from faster_whisper import WhisperModel
m=WhisperModel("small.en",device="cpu",compute_type="int8")
for e in sys.argv[1:]: print(e,"".join(x.text for x in m.transcribe(f"/home/user/out/{e}/mix.wav",beam_size=3)[0]))
