# key, text. One section = one TTS take, so the tone stays even inside it.
# The living thing is a single HTTP request. Every tool is something you do to that same request.
SECTIONS = [
 # 1. Cold open: the hook
 [("hook", "Watch this. This shop sells a brass coffee pot for four hundred and fifty dirhams. In a moment I am going to buy it for one dirham, without breaking into anything. I only change one number, in a message my own browser was already sending. That is the whole idea behind Burp Suite, and by the end of this video you will understand exactly how it works.")],
 # 2. What a request is
 [("page", "Let's start with what happens when you open any website. Your browser sends a message to the shop's computer. That message is called a request."),
  ("server", "The shop's computer reads it, and sends a message back. That reply is the response, and it is what you see on the screen."),
  ("trust", "Here is the part that matters. The shop trusts whatever your browser put in that request. It assumes that nobody changed it along the way."),
  ("why", "Why would a shop trust the browser like that. Because it is faster and simpler to build it that way, and most of the time nobody is looking. A bug hunter is the person who looks."),
  ("middle", "Burp Suite sits in the middle, between your browser and the shop. Every request stops at Burp first, so you can read it, and change it, before it goes on.")],
 # 3. Open Burp, the three tools, permission
 [("open", "This is Burp, open on a plain desktop. It has a lot of tabs, but today we only need three of them: Proxy, Repeater, and Intruder. Leave the rest alone for now."),
  ("permission", "Before we touch anything, one rule. Running these tools against a website you do not own, without written permission, is a crime in most countries. We only ever work on our own lab, or on a program that has invited us in. Here, the lab is a small practice shop that runs only on this computer. Keep that rule above everything else in this video.")],
 # 4. Proxy, HTTP history, scope
 [("browser", "Burp comes with its own browser. When I open it, every page I visit is sent through Burp on the way."),
  ("history", "I click around the shop, and over here, in the H T T P history, every request shows up in a list. This is a recording of everything my browser said to the shop."),
  ("scope", "Now I tell Burp which site is mine. I right click the shop, and choose Add to scope. The scope is the list of sites you are allowed to touch. Burp asks whether it should ignore everything else, and I say yes."),
  ("read", "Let's read one. This top line is the address the browser asked for. The lines below it are headers, extra notes the browser attaches. And at the very bottom is the part we care about today: the information the page is sending back.")],
 # 5. Intercept: change the price live
 [("cart", "Now the trick from the start. I open the coffee pot, and before I press Add to cart, I turn on one setting, called Intercept."),
  ("hold", "Intercept means: hold the next request here, and wait for me. I press Add to cart, and the shop freezes. The request is sitting inside Burp, not sent yet."),
  ("spot", "And look at what the browser was about to send. Product, coffee pot. Quantity, one. And price, four hundred and fifty. The shop told the browser the price a moment ago, and now the browser is sending it straight back."),
  ("change", "So I change it. I delete four hundred and fifty, and I type one. I press forward, which lets the message carry on. The shop receives a price of one, and believes it."),
  ("cart2", "The cart now says: total, one dirham. We did not break into anything. We changed a number the shop should never have trusted. A shop should set its own prices, on its own computer, and ignore whatever the browser claims they are.")],
 # 6. Repeater: another person's order
 [("second", "Let's find a second kind of mistake. When I finish an order, the shop shows me a confirmation, at an address that ends in a number. My order is one thousand and forty two."),
  ("repeater", "I send that same request to a tool called Repeater. Repeater lets me send one request again, as many times as I want, changing it a little each time."),
  ("oneless", "So I change one thing. One thousand and forty two becomes one thousand and forty one. I send it."),
  ("leak", "And the shop hands me somebody else's order. A different name, a different address, a phone number. The shop checked that I was logged in, but it never checked that this order was mine. The mistake has a name: broken access control, and it is one of the most common bugs in real programs.")],
 # 7. Intruder, and where to stop
 [("range", "If changing one number worked, what about all of them. For that there is Intruder. I mark the order number, and I tell Burp to try a whole range, starting from one thousand and thirty."),
  ("run", "It sends every request and lists the results. This column is the status. Two hundred means the order exists. Four hundred and four means it does not. In one short run, I have learned which orders are real."),
  ("length", "There is also a length column, which tells me how large each answer was. A real order carries a name and an address, so its answer is longer. That alone can point me straight at the records that hold real data."),
  ("slow", "Notice this message. The free version of Burp slows Intruder down on purpose. That is fine, because on a real target you are not trying to pull thousands of records anyway."),
  ("stop", "This is the hardest part to learn, and the most important. The moment you have proof that one other person's data is exposed, you stop. You do not download the rest. You write it up with two of your own test accounts, and you report it. Taking more is no longer testing. It is theft.")],
 # 8. The loop, the report, where to practise
 [("loop", "So that is the whole method, and it is always the same four steps. Look at what the browser sends. Ask what the shop is trusting that it should not. Change it. And prove the problem with the smallest example you can."),
  ("report", "A report is simply that, written down plainly: what you changed, what you saw, and why it matters. The clearer and the smaller your proof, the more a company trusts you."),
  ("practice", "Do not practise any of this on real websites. There is a free, legal place built for exactly this, the Port Swigger Web Security Academy. It gives you broken sites to attack, with a lesson beside each one. That is where you begin."),
  ("end", "You now know what Burp really is. It is a pair of hands between your browser and a website, that lets you change what gets sent, and watch what a trusting website does with it. Everything else in bug hunting is practice on top of that one idea.")],
]

if __name__ == "__main__":
    n = sum(len(t.split()) for sec in SECTIONS for _, t in sec)
    print(f"{len(SECTIONS)} sections, {sum(len(s) for s in SECTIONS)} lines, {n} words, ~{n/119:.1f} min with pauses")
