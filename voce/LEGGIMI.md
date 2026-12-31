# La voce dell'audioguida

`voce-1a.bin` e `voce-1b.bin` sono le due metà di un solo file compresso: il gioco lo scarica una volta, controlla che sia integro e lo tiene nel telefono. Non cambiarli e non toglierli.

Dentro ci sono componenti liberi fatti da altri:

- Voce italiana "Paola" (medium) di [Piper](https://github.com/rhasspy/piper), dalla raccolta [piper-voices](https://huggingface.co/rhasspy/piper-voices); registrazioni: [Voice-Dataset-Italian](https://huggingface.co/datasets/paolapersico1/Voice-Dataset-Italian). Modifica: numeri del modello ridotti a 16 bit.
- [ONNX Runtime Web](https://github.com/microsoft/onnxruntime) 1.17.3, licenza MIT.
- [eSpeak NG](https://github.com/espeak-ng/espeak-ng), licenza GPL-3.0 o successiva, nella versione per browser del pacchetto npm [@diffusionstudio/piper-wasm](https://www.npmjs.com/package/@diffusionstudio/piper-wasm) 1.0.0 (sorgenti: [rhasspy/espeak-ng](https://github.com/rhasspy/espeak-ng), [wide-video/piper-phonemize](https://github.com/wide-video/piper-phonemize)). Modifica: tenuti solo i dati di italiano e inglese.
