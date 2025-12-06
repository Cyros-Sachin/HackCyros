# Take the FLAG - Forensics Challenge Writeup

## Challenge Description

Here's your flaggg. Take it already dude... 🥀    
Given: [chall.png](assets/chall.png)   

## Overview

After downloading the given file ([chall.png](assets/chall.png)) you might think that you need to fix the PNG file somehow to get the flag as the end portion of a flag was peeking out of it. But sorry to say guys that was a fake flag XD. I guess this overall scenario makes this challenge a little bit hard. Trust me it was not intended. SORRY :). 

### Creation

I created the challenge following some simple steps:
1. I created 2 PNG files, [fake.png](assets/fake.png)(which has a fake flag) and [flag.png](assets/flag.png)(having the actual flag.) using Canva.
2. Next, I using this script [manipulate_png.py](assets/manipulate_png.py) to generate the final PNG file.
3. And thus you were provided with the [chall.png](assets/chall.png) :)


### Solution

At first you should have examine the given PNG file thoroughly. To make it easy I added the reversed [flag.png](assets/flag.png) file exactly at the middle position of [fake.png](assets/fake.png) file. A GOOD hacker would have never miss that out :). Every portion of a file is equally important.

I wrote this [solve.py](assets/solve.py) which directly gives you the required PNG file which has the actual flag. No need to calculate the number of null bytes manually.


**Flag**: zero{1t5_t00_34sY_r1Gh7?_H4v3_fUn_1f5c7ce4dae4221ab9}