import { Groq } from "groq-sdk";

const groq = new Groq({apiKey : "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" , dangerouslyAllowBrowser: true});
async function main(prompt) {
    const chatCompletion = await getGroqChatCompletion(prompt);
    // Print the completion returned by the LLM.
    // console.log(chatCompletion.choices[0]?.message?.content || "")
    return chatCompletion.choices[0]?.message?.content || ""
}

const getGroqChatCompletion = async (prompt)=>{
    return groq.chat.completions.create({
        //
        // Required parameters
        //
        messages: [
            // Set an optional system message. This sets the behavior of the
            // assistant and can be used to provide specific instructions for
            // how it should behave throughout the conversation.
            {
                role: "system",
                content: "You are having a friendly, casual conversation with a user. Respond naturally and engagingly. // Also Keep it short and precise."
            },
            // Set a user message for the assistant to respond to.
            {
                role: "user",
                content: prompt
            }
        ],
        // The language model which will generate the completion.
        model: "llama3-8b-8192",
        //
        // Optional parameters
        //
        // Controls randomness: lowering results in less random completions.
        // As the temperature approaches zero, the model will become deterministic
        // and repetitive.
        temperature: 0.5,
        // The maximum number of tokens to generate. Requests can use up to
        // 2048 tokens shared between prompt and completion.
        max_tokens: 1024,
        // Controls diversity via nucleus sampling: 0.5 means half of all
        // likelihood-weighted options are considered.
        top_p: 1,
        // A stop sequence is a predefined or user-specified text string that
        // signals an AI to stop generating content, ensuring its responses
        // remain focused and concise. Examples include punctuation marks and
        // markers like "[end]".
        stop: null,
        // If set, partial message deltas will be sent.
        stream: false,


    });
};

// Function to send a message
async function sendMessage() {
  var messageInput = document.getElementById('messageInput');
  var messageText = messageInput.value;

  if (messageText.trim() === '') {
    alert('Please enter a message.');
    return;
  }

  var chat = document.getElementById('chat');
  if (!chat) {
    console.error('Chat container not found.');
    return;
  }

  var message = document.createElement('div');
  message.className = 'message sender';
  message.textContent = messageText;
  chat.appendChild(message);

  // Clear input field after sending message
  messageInput.value = '';

  // Receive message from the model
  const response = await main(messageText);

    console.log(response);

    var resp = document.createElement('div');
    resp.className = 'message receiver';
    resp.textContent = response ;
    document.getElementById('chat').appendChild(resp);

}
document.getElementById('sendButton').addEventListener('click', sendMessage);
document.getElementById('messageInput').addEventListener('keydown', function(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
});