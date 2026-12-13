# Registering the HowAutocorrectWorks scenes in Brutalist

`AcScenes.tsx` goes in `brutalist.art/runtime/remotion/src/`. Add these two pieces to `runtime/remotion/src/Root.tsx`, then run `./art scene-index`.
This video also uses `MjYourTurn` from `MjScenes.tsx` (see `../2026-11-13-midjourney-seeds/scenes/`), plus `GpsTakeaway` and `LbTakeaway916` from earlier weeks. Its result rows use `ShzRows` from `ShzScenes.tsx` (see `../2026-11-27-how-shazam-works/scenes/`).

Import:

```tsx
import {
  AcHook, acHookSchema, AcHook916, AcCheck, acCheckSchema, AcCheck916, AcEdits, acEditsSchema, AcEdits916, AcCloud, acCloudSchema, AcCloud916, AcBars, acBarsSchema, AcBars916, AcWebList, acWebListSchema, AcWebList916, AcSentence, acSentenceSchema, AcSentence916, AcKeys, acKeysSchema, AcKeys916,
} from './AcScenes';
```

Compositions:

```tsx
      <Folder name="HowAutocorrectWorks">
        <Composition id="AcHook" component={AcHook} durationInFrames={450} fps={30} width={1920} height={1080}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acHookSchema} defaultProps={acHookSchema.parse({"typed": "teh", "fixed": "the", "typeAt": 0.0, "fixAt": 0.2457, "points": [{"text": "it doesn't understand you", "at": 0.4338}, {"text": "making a guess", "at": 0.6218, "accent": true}]})} />
        <Composition id="AcHook916" component={AcHook916} durationInFrames={450} fps={30} width={1080} height={1920}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acHookSchema} defaultProps={acHookSchema.parse({"typed": "teh", "fixed": "the", "typeAt": 0.0, "fixAt": 0.2457, "points": [{"text": "it doesn't understand you", "at": 0.4338}, {"text": "making a guess", "at": 0.6218, "accent": true}]})} />
        <Composition id="AcCheck" component={AcCheck} durationInFrames={450} fps={30} width={1920} height={1080}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acCheckSchema} defaultProps={acCheckSchema.parse({"listAt": 0.069, "words": ["tea", "tech", "ted", "tee", "ten", "the", "then", "they"], "typed": "teh", "typedAt": 0.6228, "verdict": "not on the list", "verdictAt": 0.7273, "rule": "on the list → leave it alone", "ruleAt": 0.4242})} />
        <Composition id="AcCheck916" component={AcCheck916} durationInFrames={450} fps={30} width={1080} height={1920}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acCheckSchema} defaultProps={acCheckSchema.parse({"listAt": 0.069, "words": ["tea", "tech", "ted", "tee", "ten", "the", "then", "they"], "typed": "teh", "typedAt": 0.6228, "verdict": "not on the list", "verdictAt": 0.7273, "rule": "on the list → leave it alone", "ruleAt": 0.4242})} />
        <Composition id="AcEdits" component={AcEdits} durationInFrames={450} fps={30} width={1920} height={1080}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acEditsSchema} defaultProps={acEditsSchema.parse({"typed": "teh", "headAt": 0.0433, "edits": [{"name": "delete a letter", "example": "eh", "at": 0.2326}, {"name": "swap two neighbours", "example": "the", "at": 0.2922}, {"name": "replace one", "example": "ten", "at": 0.3715}, {"name": "add one", "example": "tech", "at": 0.4815}], "count": "182", "countLabel": "different strings", "countAt": 0.7574})} />
        <Composition id="AcEdits916" component={AcEdits916} durationInFrames={450} fps={30} width={1080} height={1920}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acEditsSchema} defaultProps={acEditsSchema.parse({"typed": "teh", "headAt": 0.0433, "edits": [{"name": "delete a letter", "example": "eh", "at": 0.2326}, {"name": "swap two neighbours", "example": "the", "at": 0.2922}, {"name": "replace one", "example": "ten", "at": 0.3715}, {"name": "add one", "example": "tech", "at": 0.4815}], "count": "182", "countLabel": "different strings", "countAt": 0.7574})} />
        <Composition id="AcCloud" component={AcCloud} durationInFrames={450} fps={30} width={1920} height={1080}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acCloudSchema} defaultProps={acCloudSchema.parse({"strings": ["aeh", "ateh", "beh", "bteh", "ceh", "cteh", "deh", "dteh", "eeh", "eh", "eteh", "eth", "feh", "fteh", "geh", "gteh", "heh", "hteh", "ieh", "iteh", "jeh", "jteh", "keh", "kteh", "leh", "lteh", "meh", "mteh", "neh", "nteh", "oeh", "oteh", "peh", "pteh", "qeh", "qteh", "reh", "rteh", "seh", "steh", "taeh", "tah", "tbeh", "tbh", "tceh", "tch", "tdeh", "tdh", "te", "tea", "teah", "teb", "tebh", "tec", "tech", "ted", "tedh", "tee", "teeh", "tef", "tefh", "teg", "tegh", "teh", "teha", "tehb", "tehc", "tehd", "tehe", "tehf", "tehg", "tehh", "tehi", "tehj", "tehk", "tehl", "tehm", "tehn", "teho", "tehp", "tehq", "tehr", "tehs", "teht", "tehu", "tehv", "tehw", "tehx", "tehy", "tehz", "tei", "teih", "tej", "tejh", "tek", "tekh", "tel", "telh", "tem", "temh", "ten", "tenh", "teo", "teoh", "tep", "teph", "teq", "teqh", "ter", "terh", "tes", "tesh", "tet", "teth", "teu", "teuh", "tev", "tevh", "tew", "tewh", "tex", "texh", "tey", "teyh", "tez", "tezh", "tfeh", "tfh", "tgeh", "tgh", "th", "the", "theh", "thh", "tieh", "tih", "tjeh", "tjh", "tkeh", "tkh", "tleh", "tlh", "tmeh", "tmh", "tneh", "tnh", "toeh", "toh", "tpeh", "tph", "tqeh", "tqh", "treh", "trh", "tseh", "tsh", "tteh", "tth", "tueh", "tuh", "tveh", "tvh", "tweh", "twh", "txeh", "txh", "tyeh", "tyh", "tzeh", "tzh", "ueh", "uteh", "veh", "vteh", "weh", "wteh", "xeh", "xteh", "yeh", "yteh", "zeh", "zteh"], "real": ["the", "ten", "tea", "tech", "eh", "ted", "th", "te", "tee", "tec", "tch"], "fadeAt": 0.073, "countText": "only 11 are real words", "countAt": 0.2985, "named": [{"w": "the", "at": 0.5008}, {"w": "ten", "at": 0.6501}, {"w": "tea", "at": 0.7164}, {"w": "tech", "at": 0.7977}]})} />
        <Composition id="AcCloud916" component={AcCloud916} durationInFrames={450} fps={30} width={1080} height={1920}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acCloudSchema} defaultProps={acCloudSchema.parse({"strings": ["aeh", "ateh", "beh", "bteh", "ceh", "cteh", "deh", "dteh", "eeh", "eh", "eteh", "eth", "feh", "fteh", "geh", "gteh", "heh", "hteh", "ieh", "iteh", "jeh", "jteh", "keh", "kteh", "leh", "lteh", "meh", "mteh", "neh", "nteh", "oeh", "oteh", "peh", "pteh", "qeh", "qteh", "reh", "rteh", "seh", "steh", "taeh", "tah", "tbeh", "tbh", "tceh", "tch", "tdeh", "tdh", "te", "tea", "teah", "teb", "tebh", "tec", "tech", "ted", "tedh", "tee", "teeh", "tef", "tefh", "teg", "tegh", "teh", "teha", "tehb", "tehc", "tehd", "tehe", "tehf", "tehg", "tehh", "tehi", "tehj", "tehk", "tehl", "tehm", "tehn", "teho", "tehp", "tehq", "tehr", "tehs", "teht", "tehu", "tehv", "tehw", "tehx", "tehy", "tehz", "tei", "teih", "tej", "tejh", "tek", "tekh", "tel", "telh", "tem", "temh", "ten", "tenh", "teo", "teoh", "tep", "teph", "teq", "teqh", "ter", "terh", "tes", "tesh", "tet", "teth", "teu", "teuh", "tev", "tevh", "tew", "tewh", "tex", "texh", "tey", "teyh", "tez", "tezh", "tfeh", "tfh", "tgeh", "tgh", "th", "the", "theh", "thh", "tieh", "tih", "tjeh", "tjh", "tkeh", "tkh", "tleh", "tlh", "tmeh", "tmh", "tneh", "tnh", "toeh", "toh", "tpeh", "tph", "tqeh", "tqh", "treh", "trh", "tseh", "tsh", "tteh", "tth", "tueh", "tuh", "tveh", "tvh", "tweh", "twh", "txeh", "txh", "tyeh", "tyh", "tzeh", "tzh", "ueh", "uteh", "veh", "vteh", "weh", "wteh", "xeh", "xteh", "yeh", "yteh", "zeh", "zteh"], "real": ["the", "ten", "tea", "tech", "eh", "ted", "th", "te", "tee", "tec", "tch"], "fadeAt": 0.073, "countText": "only 11 are real words", "countAt": 0.2985, "named": [{"w": "the", "at": 0.5008}, {"w": "ten", "at": 0.6501}, {"w": "tea", "at": 0.7164}, {"w": "tech", "at": 0.7977}]})} />
        <Composition id="AcBars" component={AcBars} durationInFrames={450} fps={30} width={1920} height={1080}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acBarsSchema} defaultProps={acBarsSchema.parse({"headAt": 0.0452, "head": "the most common one", "bars": [{"word": "the", "value": 53700.0, "label": "about 54,000", "at": 0.1719}, {"word": "ten", "value": 112.0, "label": "112", "at": 0.5846}, {"word": "tea", "value": 53.7, "label": "54", "at": 0.6389}], "unit": "times in every million words", "unitAt": 0.4163, "winnerAt": 0.8471})} />
        <Composition id="AcBars916" component={AcBars916} durationInFrames={450} fps={30} width={1080} height={1920}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acBarsSchema} defaultProps={acBarsSchema.parse({"headAt": 0.0452, "head": "the most common one", "bars": [{"word": "the", "value": 53700.0, "label": "about 54,000", "at": 0.1719}, {"word": "ten", "value": 112.0, "label": "112", "at": 0.5846}, {"word": "tea", "value": 53.7, "label": "54", "at": 0.6389}], "unit": "times in every million words", "unitAt": 0.4163, "winnerAt": 0.8471})} />
        <Composition id="AcWebList" component={AcWebList} durationInFrames={450} fps={30} width={1920} height={1080}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acWebListSchema} defaultProps={acWebListSchema.parse({"head": "the web word list", "headAt": 0.1031, "items": [{"w": "teh", "rank": 27676}, {"w": "recieve", "rank": 39518}], "itemAt": [0.2166, 0.4436], "fill": ["the", "of", "and", "to", "a", "in", "is", "you", "that", "it"], "check": "checked it against a dictionary", "checkAt": 0.8036, "footnote": "wordfreq English top 50,000; dictionary: /usr/share/dict/words → 22,992 words"})} />
        <Composition id="AcWebList916" component={AcWebList916} durationInFrames={450} fps={30} width={1080} height={1920}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acWebListSchema} defaultProps={acWebListSchema.parse({"head": "the web word list", "headAt": 0.1031, "items": [{"w": "teh", "rank": 27676}, {"w": "recieve", "rank": 39518}], "itemAt": [0.2166, 0.4436], "fill": ["the", "of", "and", "to", "a", "in", "is", "you", "that", "it"], "check": "checked it against a dictionary", "checkAt": 0.8036, "footnote": "wordfreq English top 50,000; dictionary: /usr/share/dict/words → 22,992 words"})} />
        <Composition id="AcSentence" component={AcSentence} durationInFrames={450} fps={30} width={1920} height={1080}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acSentenceSchema} defaultProps={acSentenceSchema.parse({"words": ["I", "want", "to", "by", "a", "book."], "flag": 3, "sentenceAt": 0.5347, "checkAt": 0.755, "point": "can't see it at all", "pointAt": 0.3094, "pointFirst": true})} />
        <Composition id="AcSentence916" component={AcSentence916} durationInFrames={450} fps={30} width={1080} height={1920}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acSentenceSchema} defaultProps={acSentenceSchema.parse({"words": ["I", "want", "to", "by", "a", "book."], "flag": 3, "sentenceAt": 0.5347, "checkAt": 0.755, "point": "can't see it at all", "pointAt": 0.3094, "pointFirst": true})} />
        <Composition id="AcKeys" component={AcKeys} durationInFrames={450} fps={30} width={1920} height={1080}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acKeysSchema} defaultProps={acKeysSchema.parse({"typedKey": "e", "keysAt": 0.3144, "keysLabel": "which keys sit next to each other", "contextAt": 0.6173, "contextLabel": "the words around it", "sentence": ["I", "want", "to", "by", "a", "book"], "focus": 3, "source": "Google’s Gboard decoder (Ouyang et al., 2017): a spatial model of the keys plus a language model"})} />
        <Composition id="AcKeys916" component={AcKeys916} durationInFrames={450} fps={30} width={1080} height={1920}
          calculateMetadata={({props}) => ({durationInFrames: Math.ceil(((props as any).durationSeconds ?? 15) * 30)})}
          schema={acKeysSchema} defaultProps={acKeysSchema.parse({"typedKey": "e", "keysAt": 0.3144, "keysLabel": "which keys sit next to each other", "contextAt": 0.6173, "contextLabel": "the words around it", "sentence": ["I", "want", "to", "by", "a", "book"], "focus": 3, "source": "Google’s Gboard decoder (Ouyang et al., 2017): a spatial model of the keys plus a language model"})} />
      </Folder>
```
