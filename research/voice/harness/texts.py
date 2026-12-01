"""Fixed texts for the voice comparison (research/voice/report.md). Every candidate reads the same lines.

HARVARD: IEEE 1969 Harvard sentences, lists 1 and 2 (public domain), for UTMOS, WER and speed.
CONVERSATION: short lines of the kind she says, for time to first audio.
STYLES: the four listening samples. A candidate may add its own tags or instruction to the line, never other words.
LIVE_REPLIES: Claude-style replies with Ming's sound tags, for the live path (tools/voice/live_check.py).
"""

HARVARD = [
    "The birch canoe slid on the smooth planks.",
    "Glue the sheet to the dark blue background.",
    "It's easy to tell the depth of a well.",
    "These days a chicken leg is a rare dish.",
    "Rice is often served in round bowls.",
    "The juice of lemons makes fine punch.",
    "The box was thrown beside the parked truck.",
    "The hogs were fed chopped corn and garbage.",
    "Four hours of steady work faced us.",
    "A large size in stockings is hard to sell.",
    "The boy was there when the sun rose.",
    "A rod is used to catch pink salmon.",
    "The source of the huge river is the clear spring.",
    "Kick the ball straight and follow through.",
    "Help the woman get back to her feet.",
    "A pot of tea helps to pass the evening.",
    "Smoky fires lack flame and heat.",
    "The soft cushion broke the man's fall.",
    "The salt breeze came across from the sea.",
    "The girl at the booth sold fifty bonds.",
]

CONVERSATION = [
    "Hello. It's good to see you again.",
    "How was your walk by the river this morning?",
    "I wasn't sure you'd come, but I'm glad you did.",
    "I think I see what you mean, but I'm not sure I agree.",
    "Tell me more about that. What happened next?",
    "That sounds hard. Do you want to talk about it?",
]

STYLES = {
    "neutral": "The next train leaves at half past nine, so there's still a little time.",
    "warm": "I'm really glad you came back today. I was hoping you would.",
    "laughing": "Oh no, you didn't! That's the funniest thing I've heard all week.",
    "tired": "It's been such a long day. I think I just need to sit quietly for a while.",
}

REFERENCE = ("Hello. It's good to see you again. How was your walk by the river this morning? "
             "The old railway line was built in the eighteen sixties, mostly by hand.")

LIVE_REPLIES = [
    "Hello. It's good to see you again.",
    "[Laughter] Oh no, you didn't! That's the funniest thing I've heard all week.",
    "[Sigh] It's been a long day. I think I just need to sit quietly for a while.",
    "Hmm, [Uhm] I'm not sure. Can you tell me more?",
    "Oh! [Laughter] That's wonderful news. I'm so happy for you.",
    "[Breathing] Okay. Let's take it one step at a time.",
    "That sounds hard. Do you want to talk about it?",
    "Well, [Sigh] I suppose you're right. We can try again tomorrow.",
    "Wait, really? [Laughter] I didn't see that coming at all.",
    "[Uhm] Let me think about that for a second. I'll get back to you.",
    "How was your walk by the river this morning? Did you see the herons?",
    "I missed you. [Sigh] It's been quiet here without you.",
]
