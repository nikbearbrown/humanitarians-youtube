# Short for What? (long film, v3, Gate P signed 2026-12-24)

_The bracketed picture notes are the plan at signing; the finished pictures differ in places._

_Pronunciation: Tanmay Kulkarni = TAN-may Cool-car-knee (respelled in the audio script)._

_Lines in brackets and italics are on-screen plans, not spoken._

## B00 cold open
*[Twenty fact cards. Four slide into a note. The note seals. A question drops in. Tag held whenever a figure or result is on screen: "my model".]*

I had twenty facts and room for four. I picked four good ones and sealed the note. Then the question arrived, and the answer was one of the sixteen I had left behind.

## B01 the frame
*[Timeline: note written, note sealed, question arrives. Then the Card: "Know the question? Send it. Might ask more? Ask for a map. Cannot reopen the sources? Ask for more lines." Held while spoken.]*

I'm Tanmay Kulkarni, in for Humanitarians AI. Every summary goes through the same order. Someone writes it. It gets sealed. Only then does a reader bring a question to it. So there are three things to check before you ask. Do you know your question? Might you ask more? Can you still open the sources? Watch what happens to one note.

## B02 the case
*[Five documents for a hall: price, access, power, safety, timing. Four facts each.]*

Say I am booking a hall for a school science fair. I have five documents: price, access, power, safety and timing. I hand them to a helper. In tools like Claude Code, that helper can be a subagent. It reads in its own space and sends back a summary.
*[Source card: Claude Code docs, "Create custom subagents".]*

## B03 written blind
*[Note: hire fee, deposit, capacity, closing time. Question card: can a judge who uses a wheelchair get in?]*

My helper writes back the fee, the deposit, the capacity and the closing time. Sensible. Then I ask whether a judge who uses a wheelchair can get in. Nothing in the note says. The helper did nothing wrong. It wrote before anyone had asked.

## B04 count it
*[Predict card: "A question needs two facts. Guess the chance both are in the note." Hold.]*

So I counted. In my model any fact is equally likely to be the one that matters, and the note holds four of twenty. A question that needs one fact gets answered one time in five. Now guess: what if it needs two?
*[Bars: 20 percent, 3 percent, 0.35 percent.]*

About three times in a hundred. Three facts, fewer than one in two hundred. I did not expect it to fall that fast.

## B05 just make it longer
*[Note grows to eight lines. Bars: 40, 15, 5.]*

The obvious fix is a longer note. Double it to eight lines, and one fact goes to forty percent. Two facts, only fifteen.

## B06 when blind is fine
*[Questions piled by popularity. Note keeps the four likeliest. Three bars: 37, 58, 89, from mildly to very lopsided.]*

A blind note is not always bad. If a few questions are far more likely than the rest, and the helper knows which, the same four lines do much better. In my most lopsided case, they answered about nine in ten. A predictable reader is easy to write for.

## B07 pass the question down
*[The question card travels with the documents to the helper.]*

If I do know my question, I should send it with the documents. There are four access facts and I have four lines, so in my model they all fit and the answer is there. With more facts than lines, some would still be left out. Anthropic's write-up on its research system says each subagent needs an objective and an output format, among other things.
*[Source card: "How we built our multi-agent research system", 2025.]*

The objective is where the question goes.

## B08 the second question
*[Guess card, held. Note full of access facts. New question: what is the deposit? Line chart: tailored equals chance of same topic; blind flat at 20.]*

After access, I ask about the deposit. Which note would you rather be holding, the tailored one or the blind one? A note built around access has no room for it. In my model, the tailored note answers the next question only as often as that question stays on the same topic. Below one time in five, the blind note does better.

## B09 keep a map
*[Four-line note, and beneath it a separate strip of five short labels. One document opens.]*

So I ask for one more thing, outside the four lines: a map. Five short labels saying what is in which document. When a new question comes, I open the right one instead of all five. Even if one fact in ten is filed somewhere unexpected, I open about one and a quarter documents on average. The map is not free. It is extra space on top of the note. And it only helps if I can still open the documents. If I cannot, my other choice is a longer note.
*[Source card: same research-system post, appendix: pass "lightweight references" back.]*

## B10 not new
*[Two source cards side by side.]*

I did not invent this idea. A paper from nineteen ninety-nine, on what it calls the information bottleneck, defines what is relevant in one signal by what it says about another. And Anthropic warns that when a long conversation is compressed too hard, it can lose details whose importance only shows up later. My part is a small count, in a model I built. Real agents are messier, and I have not measured them.

## B11 your turn
*[The Card: "Know the question? Send it. Might ask more? Ask for a map. Cannot reopen the sources? Ask for more lines." Then the copyable request.]*

Back to the three checks. If you know your question, send it. If you might ask more, ask for a map. If you cannot reopen the sources, ask for more lines. Here is a request you can copy. My question is this. I may ask others, so also list what each source covers, and tell me what you did not read. Then check the reply. A good one answers the question and tells you where to look next. A weak one gives you confident general points and no way back.

## B12 close
*[Title card.]*

A summary is short for something. Say what. I'm Tanmay Kulkarni, for Humanitarians AI.
