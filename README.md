# BERT Emotion Music Chatbot

This project detects a user's emotion from chat text with BERT and recommends songs that fit the detected mood.
The UI also lets the user choose a preferred song language before chatting.

## BERT model used

The training script uses **`bert-base-uncased`** from Hugging Face.

Why this model:

- It is a true BERT encoder, widely used and easy to understand.
- It performs well on short user text after fine-tuning.
- It is uncased, so inputs like `I AM NOT OKAY` and `i am not okay` are treated consistently.
- It is small enough to train on Kaggle/Colab with a GPU.

The app expects your fine-tuned model in:

```text
models/goemotions-bert/
```

If that folder does not exist yet, the app falls back to a public GoEmotions-compatible model so the UI can still run while you prepare your Kaggle-trained checkpoint.

## Dataset

Use the GoEmotions dataset from Kaggle. The notebook input link you shared is:

```text
https://www.kaggle.com/code/debarshichanda/goemotions-starter-notebook-with-basic-eda/input
```

The underlying Kaggle dataset slug used by the training script is:

```text
debarshichanda/goemotions
```

The training code can read Kaggle CSV or TSV files from nested folders. It supports
both one-column-per-emotion labels and GoEmotions label-index columns.
It trains a multi-label classifier with label weighting and saves validation-tuned
thresholds to improve rare and negative emotion detection.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Train on GoEmotions from Kaggle

First configure Kaggle credentials. Place your `kaggle.json` in:

```text
C:\Users\<you>\.kaggle\kaggle.json
```

Then run:

```powershell
python train.py --download-kaggle
```

You can also train from already downloaded CSV files:

```powershell
python train.py --data-dir data/goemotions
```

The trained model is saved to:

```text
models/goemotions-bert/
```

## Run the chatbot UI

```powershell
streamlit run app.py
```

If PowerShell says `streamlit` is not recognized, use one of the included
launchers instead:

```powershell
.\run_app.ps1
```

or:

```powershell
.\run_app.bat
```

This project currently uses the bundled Python runtime at:

```text
C:\Users\AMAN ARIF\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe
```

## Custom song language

Use the sidebar dropdown in the app to choose the recommendation language.
The current catalog supports:

```text
English, Hindi, Kannada, Tamil, Telugu, Malayalam, Marathi, Bengali, Punjabi, Spanish, Korean, Japanese
```

To add another language, edit `SONG_CATALOG` in `songs.py` and add the new
language name to `SUPPORTED_LANGUAGES`.

The chatbot also understands language requests inside the message, for example:

```text
I want songs in Hindi
Kannada songs please
I feel sad, recommend Tamil songs
```

## Accuracy notes for negative sentences

The model is trained as a multi-label classifier because GoEmotions texts can contain more than one emotion. This helps with negative sentences like:

- `I am not happy with how they treated me.`
- `I do not feel angry, just disappointed.`
- `I am scared but trying to stay calm.`

The inference code also handles negation-sensitive text by relying on BERT's full sentence context instead of keyword matching. No simple word-list rules are used for emotion detection.
