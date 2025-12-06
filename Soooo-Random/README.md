# Sooooo Random - Crypto Challenge Writeup

## Challenge Description

Now don't hate me for this challenge :)   
Trust me, I'm too innocent for this world.   
I just need the key to reach heaven !!!!  

Given: [chall.txt](assets/chall.txt)

## Overview

This was a typical cryptography challenge including both encryption and encoding.

### Creation

1. I encoded the flag in ROT-47 -> Base85 -> Base 58 accordingly from [Cyberchef](https://gchq.github.io/CyberChef/)
2. Next, I encoded the resultant cipher using Whitespace language from [dcode.fr](https://www.dcode.fr/whitespace-language)
3. With the resultant whitespace output I use XOR encryption with key "doradaybendita" from rockyou.txt
4. This gives the [chall.txt](assets/chall.txt)


### Solution

From the hint where I mention the word "key", it was obvious that at first there was a key base encryption and and ofcourse XOR is the heart of CTF :). Now you guys may think to bruteforce the key, on what basis you will bruteforce? So rather bruteforce the key let's try something better.  

Let's use XOR cipher from [dcode.fr](https://www.dcode.fr/xor-cipher)  
First of all we can search for a potential key size.  

![Alt text](assets/analyse.png?raw=true)  

Since the max probability shows key size 15, we can try with that.  

Mentioning the field **Knowing the key size (in bytes): 15** we get this:  

![Alt text](assets/key1.png?raw=true)  

As we can see may text like "doraday", "dora", "doradayben" etc. 

Now you can search for "doraday" in rockyou.txt, you will get "doradaybendita" which is the key.

![Alt text](assets/key_in_rockyou.png?raw=true)

Since we got the key we can use [Cyberchef](https://gchq.github.io/CyberChef/) to decode it.

![Alt text](assets/white.png?raw=true)

Decoding this whitespace cipher using [dcode.fr](https://www.dcode.fr/whitespace-language), it gives another cipher **8UvXRCDKrgUBo9LuibkinLXVn64Gxs3J8LLvJpLHAbBq8CQVXgnNVdi36mEGumk56B8kZMfE37xXy7tLMqE7mKxPE8Aef**

![Alt text](assets/decode_wsp.png?raw=true)

Finally we can decode the cipher from Base58 -> Base85 -> ROT-47 accordingly.

![Alt text](assets/flag.png?raw=true)

**Flag**: zero{7h3s3_cRyp70_G3t71ng_50_m1d_L0L_1f311de459cb473d}