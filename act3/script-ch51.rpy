label sh_ch51:
    label .s1:

        $ set_window_tint(TINT_YUMI)

        scene bg school_dormhanako_empty
        with locationchange

        play music music_moonlight fadein 4.0

        tay "The ceremony should be over by now."

        play sound sfx_dooropen

        "Having checked my watch, I walk up to the room's door and open it, so when Mister Nakai and Miss Satou return here, they'll know that it's okay to enter. Hopefully, they've been able to find Miss Inoue as well. That would be convenient."

        nvl clear
        nvl show dissolve

        n "My gaze once again wanders around the room. I've worked here for nearly two years now, and I've been Miss Hanako's therapist for equally as long, but this is the first time I've actually been in her room."
        n "{vspace=30}The one time she was in such a bad shape that I deemed it best to accompany her here—the day Mister Nakai got hospitalized—we parted ways at the door."
        n "This was her own little sanctum, and she had the habit of locking herself up here whenever she felt distressed. That was sometimes a little frustrating, since it also sometimes caused her to miss appointments, but I've never considered asking the dormkeeper to let me in here."
        n "For a person who had no place to call home except for this little room, violating its sanctity would have been a fatal breach of trust."

        nvl clear

        n "Despite this place having been the closest thing she's had to a place to call her own, I don't think she ever really decorated it accordingly. From what I've heard, it's always remained very bare bones. Miss Satou's room may actually have been easier on the eyes, ironically enough."
        n "I've always been curious as to why. It's not due to the lack of preferences. During one session, I gave her a few catalogs and asked her to come up with decorating advice for a girl around her age."
        n "She knew it was a test of some sort, but still went along with it, and the result might have been one of the girliest rooms one could imagine. She obviously had very specific tastes, yet when I asked if she'd consider dressing up her own room a little, she said she wasn't interested."
        n "{vspace=60}Maybe she saw no reason to make a place homey that she knew she was going to lose when her time here ran out."

        nvl hide dissolve

        "My thoughts are interrupted by the sound of voices coming from the hallway."
        lis "Hisao, do you see her anywhere?"
        hin "Not yet, Lilly, but she said she'd be here."
        "Voice" "Didn't you guys say that Hanako wasn't out of her room yet when you left?"
        "I recognize two of the voices as the ones belonging to Mister Nakai and Miss Satou. The third one is unfamiliar to me. It must mean that Miss Inoue is tagging along too. That's good."
        hin "That's right. Why?"
        "Voice" "Because I can see that her door's open."
        hin "That's strange. There have been times when Hanako has kept her door unlocked, but she's never kept it open as far as I remember. Let's go see."
        "Well, I suppose this is it. I get up from the desk chair I was sitting on and turn towards the door."

        show naomi basic_neutral_close at offscreenright
        with None

        show naomi basic_shock_close at right
        with { "master": Dissolvemove(1.0) }

        nai "Hey Hanako, are you th...?"
        "A girl with distinctive bleached hair comes walking into the room and lets out a shocked gasp."
        nai "WHAT THE HECK?"

        show naomi basic_neutral_close
        with chchange
        show hisao basic_shock_uni_close at center
        with charaenter

        hin "Naomi, what's wrong? Is something... HUH?"
        "Next is Mister Nakai, who seems as surprised as Miss Inoue."
        lis "Hisao, what is it? Is she there? What do you see?"
        "And finally Miss Satou enters the room, a worried look on her face."

        show lilly cane_reminisce_close at left behind hisao
        with charaenter

        show hisao cross_speak_uni_close
        with chchange

        hin "Ummm... Miss Takawa is here, Lilly. But Hanako isn't. And neither is anything else."

        show lilly cane_sad_close
        with chchange

        lis "Neither is anything else? What do you mean?"

        show naomi basic_concern_close
        show hisao basic_worry_uni_close
        with chchange

        hin "The room's completely empty except for the furniture. It's like... like..."
        "I nod gravely."
        tay "Like she has already left? Yes, I'm afraid so."

        show lilly cane_concerned_close
        with chchange

        "Miss Satou's worried look becomes pained."
        lis "Already left? But... When? Why? And... Where?"
        tay "Please take a seat on the bed."

        show hisao cross_frown_uni_close
        with chchange

        "I sit down on the desk chair again, and the three graduates hesitantly sit down across from me. Mister Nakai has a scolding expression on his face."
        hin "Miss Takawa, have you been here all this time? Did you see Hanako walk out of here and simply let her?"
        "I shake my head."

        show hisao basic_worry_uni_close
        with chchange

        tay "Miss Ikezawa already left the school early this morning. When the three of us spoke earlier today, she was already gone."
        "I apologetically bow my head."
        tay "I apologize for not telling you this sooner, but I felt that you probably had enough on your mind already and didn't want to make you more worried than you already were while attending the ceremony."

        show lilly cane_reminisce_close
        with chchange

        "Miss Satou makes an uncharacteristically impatient gesture as if to urge me not to waste time talking about trivial matters such as a ceremony."
        lis "Miss Takawa, we appreciate your concern, but please tell us what you know about Hanako. Why would she just up and leave like this? Is it... something we did?"
        "There's a guilty look on her face that catches my attention. Miss Hanako will have to excuse me for inquiring about this."
        tay "Miss Satou, has something happened between Miss Ikezawa and you over the last few days?"

        show naomi basic_neutral_close
        show lilly cane_offended_close
        show hisao cross_neutral_uni_close
        with chchange

        "Miss Satou seems a bit put off by my question. Was it an inappropriate question or is she simply impatient to hear about her best friend?"
        lis "Miss Takawa, please..."
        tay "I will tell you all I can afterwards."

        show lilly cane_sad_close
        with chchange

        "Miss Satou hesitates for a moment, but then tells me about how she and Mister Nakai were discussing what to do about Miss Hanako last night, only to discover she was actually listening in. Mister Nakai added that Miss Hanako seemed upset, maybe even a bit angry."
        tay "Hmmm... That might have played a role. Thank you, Miss Satou. And you too, Mister Nakai."

        show lilly cane_reminisce_close
        show hisao cross_speak_uni_close
        with chchange

        hin "Played a role?"
        tay "I ran into Miss Ikezawa when I arrived here early this morning. She was waiting for me near the school gate. She was carrying her backpack, and there were two suitcases standing nearby, undoubtedly belonging to her."
        tay "When I asked her what she was doing here this early, she told me she was planning to leave."
        lis "Did she tell you why she was leaving or where she was headed?"
        tay "She wouldn't tell me where she was planning to go, if she even knew herself. She did tell me about her motivation, which was along the lines of... hmmm... No longer wanting to be a burden on others."

        show naomi basic_concern_close
        show lilly cane_tearedup_close
        show hisao basic_worry_uni_close
        with chchange

        "The hurt look on their faces is particularly excruciating to watch. Miss Satou in particular looks crushed. When she answers, I have to strain to hear it."
        lis "{slowtype}But... she... isn't. Why did she have to do this?"
        tay "I wasn't very fond of her plan myself and spent some time trying to talk her out of it. Unfortunately, without much success."
        tay "I did make a quick phone call to the school administration in order to ask about your exam results, and she seemed relieved when I told her that both of you passed."
        tay "It didn't convince her to remain on the school grounds for today, but I think you nevertheless took a load off her shoulders."

        show naomi basic_neutral_close
        show hisao cross_neutral_uni_close
        show lilly cane_displeased_close
        with chchange

        "Mister Nakai gives me an inquisitive look."

        show hisao cross_speak_uni_close
        with chchange

        hin "So you have no idea where she could be headed?"

        show hisao cross_neutral_uni_close
        with chchange

        tay "I might. I urged her to go somewhere where I could get in touch with her."
        hin "Somewhere?"
        tay "That's the tricky part. I could tell you, but that would involve me breaking my client confidentiality with her and I'm afraid I can't afford to let that happen."

        show hisao basic_frown_uni_close
        show lilly cane_sad_close
        with chchange

        hin "Even though after today she won't be a client of yours any longer?"
        tay "That doesn't really make a difference. I wouldn't be able to do my job any longer if the rest of my clients were to believe that my confidentiality only lasts until graduation."

        show naomi basic_annoyed_close
        show lilly cane_reminisce_close
        with chchange

        "Miss Inoue makes a face."
        nai "You've gotta be kidding me. So you have an idea where she is, but you won't tell us? What are we supposed to do? Just wait until she comes floating to the surface, as it were? Why even tell us all this at all?"

        show naomi basic_neutral_close
        show hisao basic_neutral_uni_close
        show lilly cane_displeased_close
        with chchange

        tay "I had a reason for calling you here. Please take a moment to reach under the bed you're sitting on. Be careful not to damage them."

        show naomi basic_confused_close
        show hisao basic_neutral_uni_close
        show lilly cane_surprised_close
        with chchange

        nai "Huh? Hey, she's right. There's something under here."
        "Mister Nakai and Miss Inoue get on their hands and knees and reach under the bed. Moments later, they pull out what was hidden there."

        show flower_arrangement_1:
            truecenter
            xalign 0.0 ypos 0.7 alpha 0.0
            ease 1.0 ypos 0.5 alpha 1.0
        
        pause 0.5

        show flower_arrangement_2:
            truecenter
            ypos 0.3 alpha 0.0
            ease 1.0 ypos 0.5 alpha 1.0

        pause 0.5

        show flower_arrangement_3:
            truecenter
            xalign 1.0 ypos 0.7 alpha 0.0
            ease 1.0 ypos 0.5 alpha 1.0

        pause 1.0

        show flower_arrangement_1:
            truecenter
            xalign 0.0 ypos 0.5 alpha 1.0
        show flower_arrangement_2:
            truecenter
            ypos 0.5 alpha 1.0
        show flower_arrangement_3:
            truecenter
            xalign 1.0 ypos 0.5 alpha 1.0

        "Three beautiful flower arrangements, each of them with a small card attached. The one with the card printed in Braille looks rather odd, the flowers' colors not really complementing each other well like the other two do."
        "When Miss Hanako was making that one, I wondered what her reasoning behind it was. But when taking it to her room, I noticed that it was much more fragrant than the others. It must have been made specifically with Miss Satou's blindness in mind."

        show flower_arrangement_1:
            ease 1.0 ypos 0.7 alpha 0.0
        show flower_arrangement_2:
            ease 1.0 ypos 0.3 alpha 0.0
        show flower_arrangement_3:
            ease 1.0 ypos 0.7 alpha 0.0

        pause 1.0

        hide flower_arrangement_1
        hide flower_arrangement_2
        hide flower_arrangement_3

        show lilly cane_displeased_close
        with chchange

        "Miss Hanako's friends look confused for a second as they each take the arrangement that was meant for them. Miss Satou runs her hand through the flowers and takes in their scent. Then she gives me an unsure look."
        lis "Are these...?"
        tay "These are Miss Ikezawa's graduation gifts to you. She asked me to give them to you. Please accept them."

        show naomi basic_sheepish_close
        show hisao basic_sweet_uni_close
        show lilly cane_weaksmile_close
        with chchange

        "Their expressions slowly change from puzzlement to awe, though still with a clear hint of sadness."
        nai "Wow, these are really pretty. But where did they come from?"
        tay "She made them herself. Miss Ikezawa and I usually play board games during our sessions. They help her relax. She hasn't been in the mood for games lately, so I suggested an alternative. I had her work on these little gifts for you instead."
        tay "She picked out the flowers and materials and we had them delivered at my office. She has spent the last few sessions putting them together."
        tay "Just between you and me, I think she has a knack for this. Perhaps not so surprising for someone whose first name means ‘flower girl’."
        hin "They're beautiful."
        tay "She also prepared two sets of cards. One set with a congratulatory message and another one with a consolation. I attached the right cards to the pieces just before hiding them here."
        "I smile sheepishly at Miss Satou."
        tay "I'm afraid I don't read Braille, so I really hope I didn't accidentally attach the wrong note to your arrangement."

        show lilly cane_smileclosed_close
        with chchange

        lis "Don't worry, it's the right one. Did... Hanako really make these?"
        tay "She did. I'm afraid that Miss Ikezawa has known what her own exam results were going to be long before this day arrived. She might even have known that she wasn't going to make it in before she even started those entrance exams."
        tay "They weren't particularly easy, and one would need complete focus in order to do well. In the end, there were probably far too many things tugging at her and holding her back for her to have a realistic chance of success. I'm sure you'll understand that she was not looking forward to this day."
        tay "These presents were her attempt at... hmmm... lightening the mood, so to speak. She was quite worried about how her exam results were going to affect you today."
        tay "Although to be honest, I think just working on these also provided her with a limited means of distraction. It made the last few days here more bearable for her."
        "I smile sadly at Miss Hanako's friends."
        tay "Please consider these the smile and well-wishes she wanted to have for you today, yet could not give you in person due to her own circumstances. I hope that despite Miss Ikezawa's situation, you will still be able to feel pride and a measure of happiness today."

        show naomi basic_neutral_close
        show hisao basic_neutral_uni_close
        show lilly cane_displeased_close
        with chchange

        "A conflicted expression appears on their faces."
        "I find myself wondering once more whether I shouldn't have taken the risk of pushing Miss Hanako to stay here today just a little bit harder. Her friends are touched by her gesture, that much is obvious."
        "If Miss Hanako had been the one to give them these gifts personally, I'm sure she would have been looking at three huge smiles right now. It's obvious that the main thing on their mind right now is still worry about their friend."
        "Eventually, Miss Satou speaks up."
        lis "Miss Takawa, you said something about getting in touch with Hanako. Are you planning to do so?"
        tay "I am, Miss Satou. As I'm sure Miss Inoue here can attest, whenever a student here fails their entrance exams, it is customary for that person's homeroom teacher to have a talk with him or her and discuss the options available to them."

        show naomi basic_serious_close
        with chchange

        nai "Yeah, I had that talk with Mutou and Hoshino after I screwed up on the Center Test. They told me that if my parents could afford it, my best option was to attend a cram school for a year and try again next January."
        nai "Hoshino felt that I had enough academic ability to succeed the next time, assuming I'd be less reckless with my condition."
        nai "We found a cram school in my hometown that has someone with a first aid diploma on duty, and the people here are now in contact with him to instruct him on how to deal with me if I have a fit."

        show naomi basic_neutral_close
        with chchange

        tay "We had a meeting about today's exam results this morning, and Miss Ikezawa was brought up as well. I volunteered to take the task of having this talk with Miss Ikezawa off Mister Mutou's hands."
        tay "I intend to get in touch with her later today. But... I cannot have this kind of talk with her if she does not trust me. So..."

        show naomi basic_concern_close
        show hisao basic_worry_uni_close
        show lilly cane_reminisce_close
        with chchange

        hin "You... Don't want us to try and find her?"
        tay "Miss Ikezawa has had a few very rough months and is probably still not really sure what she wants to do now and where she wants to go. She might need a little bit of time to sort things out for herself. I might be able to help her a bit, but in the end, she'll have to make the final call herself."

        show hisao basic_speak_uni_close
        with chchange

        hin "A little bit of time?"

        show hisao cross_neutral_uni_close
        show lilly cane_sad_close
        with chchange

        tay "A few days maybe. When I talk to her, I'll try to convince her to contact you. If you haven't heard anything from her in... say... three days, feel free to give me a call."
        "I reach into my pocket and give a card with my phone number to each of the three graduates sitting in front of me. Mister Nakai looks a bit doubtful as he takes the card."

        show hisao cross_frown_uni_close
        with chchange

        hin "Days?"
        tay "There is no need to worry about her safety."

        show hisao cross_worry_uni_close
        show lilly cane_sad_close
        with chchange

        "There's a short silence, but then Miss Hanako's friends give a resigned nod."
        lis "Miss Takawa?"
        tay "Yes, Miss Satou?"

        show lilly cane_tearedup_close
        with chchange

        lis "If you talk to her, please tell her that... I'm sorry."
        "I study the expression on Miss Satou's face for a second and sigh."

        show lilly cane_reminisce_close
        with chchange

        tay "I think you've already apologized enough as it is for your part in this whole situation, Miss Satou. I doubt Miss Ikezawa even holds you responsible to begin with, so try not to blame yourself too badly for what happened. In the end, neither you nor Miss Ikezawa were truly responsible."
        tay "If I had to point fingers, I would say that the real culprits are Miss Ikezawa's anxieties and the things that created them, not Miss Ikezawa herself."

        show lilly cane_sad_close
        with chchange

        "The half-hearted nod I get in response isn't really the answer I was hoping for, but it'll have to do."
        tay "I think I've pretty much said all I came here to say. If none of you have any further questions, then perhaps it is better to take our leave here. I'm sure your parents are wondering what's keeping you."

        hide naomi
        hide hisao
        with charaexit

        show lilly cane_displeased_close at center
        with charamove

        "Mister Nakai and Miss Inoue wearily get up, but Miss Satou remains seated."
        "For a moment, she appears deep in thought, but then nods and turns to me."

        show lilly cane_weaksmile_close
        with chchange

        lis "Miss Takawa, I have one more request to make of you if it's not a problem."

        stop music fadeout 2.0

        scene black
        with Dissolve(2.0)

        if _in_replay:
            return

    label .s2:

        $ set_window_tint(TINT_YUMI)

        scene bg school_dormext_full
        with shorttimeskipsilent

        play music music_night fadein 4.0

        tay "Hmmm. Still nothing."
        "I shrug and put my cell phone away. As expected, Miss Hanako still has her own phone turned off."
        "I had been hoping to get lucky and be able to inform her how her friends reacted to her gifts, but I suppose that'll have to wait."

        show hisaomom normal at twoleft
        show hisaodad normal at tworight
        show hisao basic_neutral_uni at center
        with charaenter

        "After leaving the dorm building, Miss Hanako's friends were greeted by their parents who had been waiting for them outside."

        hide hisaomom
        hide hisaodad
        hide hisao
        with charaexit

        show lilly cane_reminisce at left
        show karla basic_confused at center
        show hiroyuki thinking at twoleft
        show akira basic_distant at tworight
        with charaenter

        "They're standing outside of earshot range—well, my earshot range at least, which has admittedly been decreasing a bit over the last few years—but from the looks of it, they're currently trying to explain the situation to their parents to the best of their ability."

        hide hiroyuki
        hide karla
        hide akira
        with charaexit

        show lilly cane_sad at twoleft
        with charamove

        show hisao basic_neutral_uni at center
        show naomi basic_serious at tworight
        with charaenter

        "Eventually I see Miss Inoue walk up to Mister Nakai and Miss Satou and take out her phone. I don't need to hear their words to comprehend what's going on."
        "They're probably exchanging phone numbers in order to make sure that they're all kept in the loop when one of them hears more about Miss Hanako."

        show karla basic_cheerful at right behind naomi
        with charaenter

        show naomi bend_smileclosed:
            xzoom -1.0
        with chchange

        show lilly cane_weaksmile
        show hisao basic_pout_uni
        with chchange

        "Upon finishing, Miss Inoue exchanges greetings and polite bows with Mrs. Satou and then waves goodbye to Mister Nakai and Miss Satou before walking off together with her parents."

        show lilly cane_sad
        with chchange

        show hisao basic_worry_uni:
            xzoom -1.0
        with chchange

        hide karla
        hide naomi
        with charaexit

        show hisaomom normal at tworight:
            xzoom -1.0
        with charaenter

        show hisaodad normal at right
        with charaenter

        "Mister Nakai and Miss Satou merely stand there for a bit until Mister Nakai's mother pats her son's shoulder and gives what appears to be an indication that they'll be leaving soon, too."

        hide hisaomom
        hide hisaodad
        with charaexit

        show lilly cane_sad at tworight
        show hisao basic_worry_uni at right behind lilly
        with chchange

        show hiroyuki awkward at twoleft
        show karla basic_confused at center behind hiroyuki
        show akira basic_lost at left:
            xzoom -1.0
        with charaenter

        "Before they can part though, I see Miss Satou's older sister suddenly gesture in my direction, and her parents turn their heads to look my way as well. I approach them and bow politely."

        show lilly cane_displeased
        show hisao basic_neutral_uni
        show hiroyuki serious
        with chchange

        tay "Good afternoon and congratulations on your son's and daughter's succesful graduation. I hope this day will be a special one to you despite the fact that Miss Ikezawa couldn't attend."
        "Nobody really seems sure how to react at first, but eventually they return my bow, and we exchange introductions. Miss Satou's father, a tall and stern-looking man, gives me a long look-over."

        show hiroyuki speak
        with chchange

        hys "Miss Takawa, our daughter has just explained the situation to us, but there is still one thing I am rather curious about. You mentioned making contact with Hanako and discussing the available options with her."
        hys "Exactly what options are you going to bring up? And... What option are you planning to recommend? Are you... aware of all the options she has?"

        show hiroyuki serious
        with chchange

        tay "To be honest, I would like to discuss the options and my reccomendation with Miss Ikezawa herself before discussing them with anyone else."
        tay "But if there's any specific suggestion you have in mind then this would probably be a good opportunity to discuss it with me, if you can spare a few moments."

        show hiroyuki thinking:
            xzoom -1.0
        show karla cross_ponder
        with charachangealways

        pause 1.0

        show hiroyuki serious:
            xzoom 1.0
        show karla basic_confused
        with charachangealways

        "Truth be told, I've been wanting to have a talk with Mister and Mrs. Satou for quite some time, so I hope they'll accept. I see them exchange a short glance and then nodding."

        show hiroyuki speak
        with chchange

        hys "Very well. We are at your disposal."
        tay "I'm glad to hear that. My office is on the upper floor of the nurses' building. It's not very far from here."

        hide akira
        hide lilly
        with charaexit

        show hiroyuki serious at left
        show karla basic_confused at twoleft behind hisao
        show hisao basic_neutral_uni at center
        with charamove

        show hiroyuki smileclosed:
            xzoom -1.0
        show karla basic_smileclosed:
            xzoom -1.0
        with chchange

        show hisaomom normal at tworight:
            xzoom -1.0
        with charaenter

        show hisaodad normal at right
        with charaenter

        "Mister and Mrs Satou turn to Mister Nakai's parents and say their goodbyes, congratulating them once more on their son succesfully passing the exams. Then they turn to Mister Nakai himself."
        hys "Mister Nakai, I am certain we will meet again in the future sometime, so please stay well until then."
        kas "Yes, please take good care of yourself."

        show hisao basic_smile_uni
        with chchange

        hin "You too, sir, madam."

        show hisao basic_sweet_uni
        with chchange

        "He briefly turns to me."
        hin "Thank you for all your efforts on Hanako's behalf, Miss Takawa."
        tay "My efforts were not any more important than your own, Mister Nakai. Perhaps we will speak again soon. Until then."

        hide hiroyuki
        hide karla
        hide hisaomom
        hide hisaodad
        with charaexit

        show hisao basic_worry_uni at tworight
        with charamove

        show akira basic_ponder at left:
         xzoom -1.0
        with charaenter

        show lilly back_sad at tworight:
            xpos 1240
        with charaenter

        "I bow and then head off with Miss Satou's parents following me. I look back one more time and see Miss Satou and Mister Nakai sharing an embrace."
        "A parting like this, even though it's most likely temporary, must be difficult for both of them."

        scene bg school_therapist
        show hiroyuki serious_close at twoleft
        show karla basic_smileclosed_close at tworight
        with Fade(1.0, 0.0, 1.0)

        tay "Please enjoy."

        show hiroyuki smile_close
        with chchange

        "I hand Mister and Mrs. Satou their bowl of tea, and we all take a careful sip. Mister Satou gives an appreciative nod at the taste and then proceeds to sweep the room with his gaze."
        hys "You have quite an impressive and unique work environment, if I may say so. Is this a common practice for people in your profession?"
        "I chuckle. It's far from the first time I've heard that question."
        tay "In a way it is, I think. Creating a calming and non-threatening atmosphere is an essential part of our jobs. If a client cannot relax, they usually cannot work with us. Although... hmmm... I've been told that I have taken the principle a little farther than most."
        tay "But I believe it to be important to ensure this place does not resemble a doctor's office in any way or form. There are already enough of those kinds of rooms in this building."

        show hiroyuki eyebrow_close
        with chchange

        hys "Is it that important?"
        tay "I think so. A doctor's office cannot help but look somewhat clinical. You visit a doctor when there's something wrong with you. That's not something you want in the back of your mind when seeing a mental health professional. That is one of the two reasons."
        hys "And the other?"

        show hiroyuki thinking_close
        with chchange

        tay "This school is not a mental hospital, and we do not accept students whose condition isn't physical. But the truth is that even physical disabilities sometimes need more than mere physical treatment. Especially when a person's condition came later in life."
        tay "Accidents have the tendency to also leave marks on a person that are more subtle than missing limbs. We have students in here each year whose conditions are the result of such events and who went through a long period of hospitalization."
        tay "An office that reminds students of a hospital room would merely rile them up."

        show hiroyuki eyebrow_close
        show karla basic_smile_close
        with chchange

        "Mrs. Satou, who has remained silent until now, softly speaks up."
        kas "So your job is to help students suffering from post-traumatic stress?"
        tay "That's correct. All treatment here is voluntary, though our suggestions to them to accept treatment are more persistent with some than they are with others."
        tay "The treatment is somewhat unofficial, too, so students can have therapy sessions here without having to worry about the social stigma that society usually places on visits to mental health officials."

        show karla basic_sheepish_close
        show hiroyuki thinking_close
        with chchange

        kas "What exactly does ‘unofficial treatment’ mean?"
        tay "I may have worded that a little poorly. The students' visits are unofficial, meaning we try to remain somewhat low-key about them."
        tay "The treatment itself is a recognized therapy form. Its name is cognitive behavioral therapy. I was hired by this school because I have received official training in it."
        tay "It has proven to be quite beneficial to people suffering from various anxiety and stress disorders, including post-traumatic stress."

        show hiroyuki eyebrow_close
        show karla cross_ponder_close
        with chchange

        "Mister Satou raises an eyebrow."
        hys "I may be mistaken, but is that not a western therapy form? I was not even aware it was practiced in Japan."
        "That's a surprise. Most people simply nod whenever I mention my specialty."
        tay "You've heard of it?"

        show hiroyuki smileclosed_close
        show karla basic_smileclosed_close
        with chchange

        hys "I've read an article about it once while my wife and I were living in Scotland."
        tay "I see. It's not practiced here much. I've actually received my own training abroad. There's still official research going on that's trying to prove that the therapy is... compatible with our country's culture and mindset."
        tay "I myself have already reached my own conclusions about that, as has the school, but unfortunately my own findings do not qualify as peer-reviewed research. Still, the therapy has a proven track record. {i}*sigh*{/i} Just not an official local one."

        show hiroyuki smile_close
        show karla basic_sheepishclosed_close
        with chchange

        "Mister Satou smirks slightly."
        hys "It must be frustrating to have a specialty that's not widely in demand here."
        tay "To be very honest, I believe our mental healthcare system has a lot of room for growth. I'm not merely talking about getting rid of the extremely strong social stigma associated with psychological conditions, but also about the way we treat them."
        tay "Most mental hospitals are located about as far from ‘proper society’ as possible, so it's easier for the rest of the world to pretend that they're not there."
        tay "When people are admitted there, they're often being kept there for as long as possible, under as much medication as possible to keep them docile. It's not a system I agree with, but changing it isn't easy."
        tay "There are quite a few economic interests involved for some to keep the beds filled for as long as possible and the medicine cabinet filled to the brim. Thankfully, this school is different."

        show hiroyuki smileclosed_close
        show karla basic_sheepish_close
        with chchange

        hys "I can imagine that you would want to keep students' medication as limited as possible, since ‘docile’ students may not do well on their exams."
        "I smile."
        tay "Exactly. We're trying to keep our students' lives as normal as possible and go out of our way to prepare them for life as a productive part of society. Hence the school's desire for... hmmm... less intrusive methods of mental health treatment."
        tay "To be honest, I'm quite fond of this job. I've always loved working with children. They are our country's future, after all."
        "Maybe I'm rambling on a bit. I take another sip and look at my guests."

        show hiroyuki serious_close
        show karla basic_smileclosed_close
        with chchange

        tay "But forgive me. You did not come here to listen to an old therapist vent about the problems in her profession. Let us talk about the reason you are here... Miss Ikezawa."
        "Mrs. Satou gives me a curious glance."

        show karla basic_confused_close
        with chchange

        kas "Has Hanako had... therapy of any kind before she came here?"

        nvl clear
        nvl show dissolve

        n "Now there's a question. I strongly suspect she hasn't. Part of me rues that fact. Heaven knows she would have benefitted from it if she'd been properly counseled from the very beginning. The orphanage staff must have known that she wasn't functioning well."
        n "{vspace=30}Of course, having her committed to a psychiatric hospital, even for a little while, would have had its own issues if word got out somehow. A 'mental patient' label would have been a bigger stigma than even the burns on her face. A stigma that would make it hard for her to get a job or even a place to live."
        n "{vspace=30}Do you risk placing that kind of alienating label on a child who is already lacking a real home or family?"

        nvl clear
        nvl hide dissolve

        tay "I'm afraid I'm not at liberty to discuss that subject without her permission. I don't think it's very important right now anyway."

        show hiroyuki thinking_close
        show karla cross_ponder_close
        with chchange

        "Mrs. Satou gives an apologetic nod."
        kas "I apologize. Please forget what I just asked."

        stop music fadeout 2.0

        queue music music_drama fadein 4.0

        tay "Very well. Getting back to the subject at hand: a few months ago, I had a conversation with Mister Nakai and your daughter about Miss Ikezawa. I remember urging them to do what they could to make it through their own exams successfully."
        tay "The idea was for the two of them to become sources of stability in Miss Ikezawa's life. From what I've seen, your daughter has taken that advice to... far greater lengths than I could ever have anticipated. It's... quite the permanent solution to a temporary problem."

        show hiroyuki eyebrow_close
        show karla basic_troubled_close
        with chchange

        "Mister Satou gives me a frown."
        hys "That has to be the first time I have heard those words in that particular context."

        show hiroyuki stern_close
        show karla basic_displeased_close
        with chchange

        hys "Miss Takawa, if I may... I think all of us are aware of the fact that Hanako's situation is on Lilly's mind a lot. But I hope you are not seriously suggesting that our daughter is responsible for the offer that I have made Hanako."
        hys "I am still the head of this family, not Lilly, and as such the final responsibility for that decision lies with me. If you deem the decision an unwise one, I would like you to take that up with me as well and leave our daughter out of it."

        show hiroyuki serious_close
        show karla basic_serious_close
        with chchange

        tay "Of course. To be honest, it's probably a little early to make a final judgment on whether the offer itself was wise or not."
        hys "Has she ever told you how she feels about it? Or does that also fall under patient confidentiality?"
        tay "Client confidentiality, Mister Satou, and I'm afraid it does. That said, your offer came during an extremely stressful time for her, so I think it's too early to make a call on it."

        show hiroyuki speak_close
        show karla basic_distant_close
        with chchange

        hys "You believe the timing could have been better?"

        show hiroyuki serious_close
        with chchange

        tay "Rather than suddenly confronting her with it, you could have consulted me about it first. Your daughter and I somewhat know each other, and she knows how to contact me. I would have been happy to... ahem... subtly test the waters for you without arousing suspicion."
        tay "But said water is under the bridge right now, so there's no point in dwelling on that. That said, I'm curious what moved you to undertake such a... unique course of action."

        show hiroyuki thinkinggesture_close
        show karla basic_confused_close
        with chchange

        hys "Unique? Adoptions of adults are extremely common in this country, Miss Takawa. Hanako would be one of many, I assure you. Why, my own brother, who now runs the head office of our company, is an adoptee."

        show hiroyuki serious_close
        with chchange

        "That's not really the answer I was looking for. In fact it almost feels like a deflection."
        tay "Oh yes, adoption of promising male business heirs is quite common here, but Miss Ikezawa is neither male nor a promising heir for your family business. Mister Satou, the adoption of a female adult would be unique enough to make the local news."
        tay "I do not think you have made the offer for her to join your family because you're hoping to bequeath her your business assets."

        show hiroyuki smileclosed_close
        with chchange

        "He chuckles briefly and then shakes his head."

        show hiroyuki thinkinggesture_close
        show karla basic_smile_close
        with chchange

        hys "No, the family business has nothing to do with this. It is a more personal perspective. As you are no doubt aware, Hanako has done a great deal for our family in its time of need."
        hys "I believe that it is only appropriate that, now that she is going through a difficult time herself, we make an effort to return the favor. I consider it a matter of honor."

        show hiroyuki thinking_close
        with chchange

        tay "Yes, I've heard of your hospitalization, and I'm glad you are doing better now. I imagine you are quite grateful to her. Maybe even grateful enough to take on a life-long responsibility such as this. Speaking of which... May I ask you a question?"

        show hiroyuki eyebrow_close
        with chchange

        hys "Of course."
        tay "What... do you think about marriage?"

        show hiroyuki scold_close
        show karla basic_sheepish_close
        with chchange

        hys "W-What does that have to do with Hanako?"
        "I'm a little surprised at how defensive Mister Satou suddenly seems. I wonder if I touched a sensitive spot. Still, I'll have to make my point now. At least Mrs. Satou seems willing to humor me and gives me a curious smile."
        kas "Could you elaborate a bit, Miss Takawa?"
        tay "It is a life-long responsibility, wouldn't you agree?"

        show hiroyuki stern_close
        show karla basic_sheepishclosed_close
        with chchange

        kas "Yes, it is."
        tay "Just like a child."

        show hiroyuki awkward_close
        show karla basic_sad_close
        with chchange

        kas "Yes... just... like a child..."
        "For just a second I see a profound sadness in her eyes."
        tay "For what reasons would you marry someone?"

        show hiroyuki stern_close
        show karla basic_cheerful_close
        with chchange

        kas "That's quite an embarrassing question."
        "From the sound of her playful chuckle, I suspect she was merely being polite."

        show hiroyuki scold_close
        with chchange

        hys "Hmph, with all due respect, Miss Takawa, I believe you are out of line here."

        show hiroyuki stern_close
        show karla basic_smile_close
        with chchange

        "Mister Satou looks extremely uncomfortable, but his wife doesn't look embarrassed at all. She merely gives me a tender smile."
        kas "There's only one reason I could think of. For myself, at least. I'd have to feel a strong affection for a person in order to marry him."

        show hiroyuki thinking_close
        with chchange

        "She throws a quick side glance to her husband and smiles warmly. Her husband sighs, but doesn't respond. I nod."

        show hiroyuki serious_close
        with chchange

        tay "What if a person came along for whom you didn't feel this kind of affection, but who did you a favor too great to just ignore. What if, when asked if there was anything you could do in return, that person asked you to marry him."
        tay "Would you do it? Would you accept that life-long commitment purely out of gratitude? Out of a sense of honor?"

        show karla basic_speak_close
        with chchange

        kas "I..."

        show hiroyuki awkward_close
        show karla basic_confused_close
        with chchange

        "Mrs. Satou opens her mouth to answer, but then realization dawns on her face, on both their faces, and there's a long painful silence."
        "I give the two of them an earnest look."
        tay "I realize you are very grateful to her, but gratitude or obligation alone cannot carry a family. If you merely did this because you felt that you had an obligation to settle, she'll eventually feel that her presence is merely being tolerated and not truly accepted."
        tay "In fact, I would be surprised if this isn’t something that she has already thought of. A lot."

        show hiroyuki thinking_close
        show karla basic_sad_close
        with chchange

        "Mister Satou acknowledges my words with a short nod and a pensive look on his face. His wife, on the other hand, looks completely crushed—not completely unlike her youngest daughter when she found out that Miss Hanako had already left the school grounds."
        "She gives me a pleading look, and her words are little more than a whisper."

        show karla basic_plead_close
        with chchange

        kas "Is that... how Hanako feels? Is that how she thinks?"

        show karla basic_sad_close
        with chchange

        "There's probably a lot more to it than that, but I'm almost convinced that this is one of the reasons Miss Hanako hasn't accepted their proposal."
        tay "Miss Ikezawa has lived a very hard life, and she is still struggling to regain her faith in other people. Especially when she's feeling down, her resolve to regain it tends to falter from time to time."

        show karla basic_plead_close
        with chchange

        kas "But, this is not how it is... She's... mistaken about us..."
        "I give her a probing stare."
        tay "Do you love Miss Ikezawa, then?"

        show hiroyuki stern_close
        show karla basic_confused_close
        with chchange

        "Mrs. Satou doesn't answer. Her husband, however, gives me defensive look."

        show hiroyuki scold_close
        with chchange

        hys "To be honest, we do not know her that well. But I believe you are being a bit unfair. Can couples who visit an orphanage in order to adopt one of the children there say for sure that they know the child? Or love the child? Would you discourage that practice as well?"
        "I shake my head."

        show hiroyuki serious_close
        show karla basic_troubled_close
        with chchange

        tay "I wouldn't, but Miss Ikezawa is no ordinary orphan. She is..."
        "I pause for a moment while searching for the right words."
        tay "...a special needs child, I suppose. It's not all she is. She's a person with her own talents, hopes, dreams, and tastes. But she is carrying a lot of baggage around. Very heavy baggage. It's not something that should ever be ignored or dismissed."
        tay "We are a school here, and common school etiquette says pupils can't be late for class, or leave early, or ignore the teacher's request to form groups and work together."
        tay "Yet, we make exceptions, because we know that Miss Ikezawa's behavior isn't due to a refusal to conform, but due to an inability to."
        tay "You are right in that it's impossible to really love a person whom you do not truly know yet, but it is possible to accept a person you do not truly know yet. Unconditional acceptance would be required from the very beginning. Imagine..."
        "I think for a moment before continuing."
        tay "Imagine being at an event—a family reunion or something similar—together with her. All seems fine at first, but at some point, something suddenly happens. Something that triggers her anxieties. She panics and runs off."

        show hiroyuki awkward_close
        show karla basic_sad_close
        with chchange

        tay "There is an awkward silence around you. People look at her go. Then those people turn their gazes onto you. They say nothing, but you can see the judgment in their eyes. What will you do?"
        tay "Scold Miss Ikezawa for disrupting the harmony and making you lose face in front of your peers? Or go after her to see if she's alright?"
        tay "There's no need to answer this question, but think about it. More than the financial security, she needs the emotional security. A place to feel accepted regardless of what the rest of the world thinks of her. And people..."
        "I fold my hands and give my guests a solemn stare."
        tay "...who are not merely willing to share her joy and her sorrow, but also—if necessary—her loneliness."
        "The people in front of me merely nod and for a moment I feel like a school teacher. Then Mister Satou scrapes his throat."

        show hiroyuki thinking_close
        show karla basic_distant_close
        with chchange

        hys "We will think about what you have told us."
        tay "Thank you. There is one other thing I am a little curious about."

        show hiroyuki serious_close
        show karla basic_confused_close
        with chchange

        hys "And what would that be?"
        tay "Now that Miss Ikezawa has failed her entrance exams, what will your daughter do? I recall that she and Miss Ikezawa were set to become roommates if they both passed their exams."

        show hiroyuki thinkinggesture_close
        with chchange

        hys "That is correct. However, I have told Lilly that I would only arrange an apartment for her if she took a roommate. If I know my daughter a little bit, I think she will want to hold out for Hanako, rather than simply pick someone else as her roommate."
        hys "That would mean she will be spending her first year in the dorms, and we can give the apartment another try next year."
        tay "I can imagine she will be quite disappointed."

        show hiroyuki speak_close
        show karla basic_worried_close
        with chchange

        hys "Yes, it is very unfortunate, but it cannot be helped."

        show hiroyuki eyebrow_close
        show karla basic_confused_close
        with chchange

        tay "I was wondering... hmmm... if you wouldn't reconsider, for Miss Ikezawa's sake."
        "It sounds crazy, asking people to reconsider getting an apartment just like that. Especially with the high costs of living space these days."
        "But from what Miss Hanako has told me about their accommodations during their stay in Scotland, I’m fairly confident that money isn't the problem here."
        hys "What does Hanako have to do with this?"
        tay "Your offer to let Miss Ikezawa move in with your daughter was most generous and well-meant, but at the same time, it also put a lot of pressure on her. She knew how much your daughter was looking forward to having her own little place, and that that prospect is now gone because of her."
        tay "There's no doubt that the feeling of having failed your daughter was one of the reasons Miss Ikezawa chose to leave here early. If you were to reconsider, you'd surely spare Miss Ikezawa a tremendous burden this year."

        show hiroyuki serious_close
        show karla basic_troubled_close
        with chchange

        "Mister Satou huffs."
        hys "I understand what you are saying, but surely you see potential problems with leaving a blind girl on her own in a town she does not know."

        show hiroyuki awkward_close
        show karla basic_confused_close
        with chchange

        tay "There will be challenges, sure, but we have blind students graduating here every year and several of them go on to live relatively independent lives."
        tay "Your daughter has had 19 years to adapt to her lack of eyesight, and people like her tend to have more coping strategies than we can even imagine."
        tay "From what I have heard, your daughter is one of the most self-reliant students of her class. She may need a month, maybe two, but she'll adapt eventually."

        show hiroyuki thinkinggesture_close
        show karla basic_ponder_close
        with chchange

        hys "That still leaves us with one or two months of her needing oversight."
        tay "Perhaps one of you could be her temporary roommate—until she's grown accustomed to her new place."

        show hiroyuki thinking_close
        with chchange

        hys "Hmmmm..."
        "A short pause and then Mrs. Satou turns to her husband."

        show karla basic_plead_close
        with chchange

        kas "Maybe... I could be that roommate? For a little while. You already started your new job after all. The two of us would be living separately for a little while, but... I kind of owe Lilly something, don't I?"

        show hiroyuki eyebrow_close
        show karla basic_sad_close
        with chchange

        hys "Karla, let us speak about this at home."

        show karla basic_sheepish_close
        with chchange

        kas "Alright. Just remember that sometimes you have to endure some short-term hardships in order to make a positive difference in the long run."

        show hiroyuki smileclosed_close
        show karla basic_smileclosed_close
        with chchange

        "For a split-second I see Mister Satou smile as if enjoying some private joke."

        show hiroyuki serious_close
        show karla basic_sheepish_close
        with chchange

        "I open my notebook, thumb through a few pages and then write a phone number from one of the pages onto my business card."
        tay "If you intend to follow through with this, please call this number. It's the number of our mobility instructors' office. They're the ones helping our blind students navigate the campus when they first get here, among other things."
        tay "Surely one of them knows your daughter. They can tell you everything you need to know about helping your daughter adapt as quickly as possible."

        show hiroyuki thinking_close
        show karla basic_smile_close
        with chchange

        kas "Thank you for all your help."
        tay "Perhaps you should return to your daughters and do what you can to celebrate your youngest daughter's exam results."

        show hiroyuki smile_close
        show karla basic_sheepishclosed_close
        with chchange

        hys "We will."

        show hiroyuki eyebrow
        show karla basic_distant
        with chchange

        "We get up, and I start putting the bowls that used to hold the tea away. Mister Satou is already preparing to leave the room, but his wife seems to hesitate. When he gives her a quizzical look, she merely smiles."

        show karla basic_sheepish
        with chchange

        kas "I'll be right with you."

        show hiroyuki thinking
        with chchange

        hys "Very well."

        hide hiroyuki
        with charaexit

        show karla basic_sheepish
        with chchange

        "As her husband leaves the office, Mrs. Satou walks up to me and gives me an unsure smile."
        kas "I've... been thinking a little bit about what you said. My husband's... usually pretty sensitive about what others think of him."
        "I nod."
        tay "I think most of us are. We are very much a group-based society. Peer pressure and avoiding loss of face are some of the cornerstones of our culture."

        show karla basic_plead
        with chchange

        kas "But I don't think he'd scold her, even if her anxieties caused trouble. That night he came home after that train wreck of an open house day, he seemed genuinely troubled by what happened to Hanako. It usually takes a lot to rattle him."
        kas "I think... his first reaction might be to apologize to others if she accidentally caused a scene, but I'm sure he'd also go and see if she's alright afterwards. He has to."
        tay "You seem quite certain."
        "She smiles sadly at me."

        show karla basic_sheepish
        with chchange

        kas "Our daughters would never forgive us if we messed something like this up. We might lose them permanently."
        tay "I suppose the principle can work both ways."

        show karla cross_displeased
        with chchange

        kas "I'm not sure what you're planning to recommend to Hanako, but... she can come to us if she ever needs a place to stay. We could even arrange for her to have her own little place if she needs some extra space. The costs are not a problem. Our family has done pretty well... financially."
        tay "I think the best thing to do would be to leave this matter in her hands from now on. If she were to decide to rely on you or accept your offer at some point, she'll probably do so when she feels the time is right. If she decides not to, there's no need to ever bring it up again."

        show karla basic_sheepish
        with chchange

        kas "Alright. I'll tell my husband and our daughters."

        show karla basic_distant
        with chchange

        "She gives me a thorough look-over, almost as if analyzing me."

        show karla basic_sheepish
        with chchange

        kas "I was impressed by how passionate you were about the situation with Hanako just now. You... really seem to care about her."
        "I chuckle."
        tay "Aside from being a therapist, I also play the role of counselor from time to time here. I'm merely looking out for the best interests of those placed under my supervision. But I care a lot about the work I do."

        show karla basic_smile
        with chchange

        kas "You said before that you loved working with children."
        "I smile warmly."
        tay "I do. I hope I can keep doing this job for a long time."

        show karla basic_sheepish
        with chchange

        kas "Do you have any children?"
        tay "I've had many over the years."
        kas "I mean... Do you have any children of your own?"
        "I shake my head."
        tay "If you were faced with the decision—between being able to play an important role in the lives of many, or merely in the lives of a few... What would your choice be, Mrs. Satou?"

        show karla cross_angry
        with chchange

        kas "I wish this sort of thing wouldn't have to be a choice to begin with."

        show karla cross_displeased
        with chchange

        "The woman in front of me gives me a long look, and her gaze sends an uncomfortable shiver down my spine. I struggle for a moment to maintain my smile. There's a hint of sadness and quiet understanding in her eyes, but most of all there's... pity. I give a short cough."
        tay "Is there anything else you wish to know?"

        show karla cross_ponder
        with chchange

        "Mrs. Satou shakes her head."
        kas "I'd better get back. Lilly's probably wondering what's keeping me."
        tay "Please give my regards to your daughter."

        show karla basic_smile
        with chchange

        kas "I will. Goodbye, Miss Takawa. And good luck with Hanako."

        stop music fadeout 2.0

        scene black
        with Dissolve(2.0)

        if _in_replay:
            return

    label .s3:

        $ set_window_tint(TINT_YUMI)

        scene black
        with locationchange

        play sound sfx_phonedial

        tay "Hmmm... Again nothing."
        "I put my cell phone away and open the door of my car. Looks like Miss Hanako's phone is still turned off. I consider trying the landline, but then conclude there's no chance she'll pick that one up. Oh well, I'll just have to wait a little while longer."

        scene bg yumi_car
        with locationchange

        play music music_serene fadein 4.0

        "Before I drive away from the parking lot, I take a look back at the school. When I look at this place, I merely see the school where I work as a counselor and therapist."
        "But quite a few students must have left this place today and looked back only to realize that they will never return here—save for perhaps a reunion someday. I wonder what that feels like. Several people I've spoken to today must know by now."

        nvl clear
        nvl show dissolve

        n "While driving back home, I think back on what happened today."
        n "{vspace=30}It's certainly been an eventful day. First, my encounter with Miss Hanako at the school gate this morning, followed by a rather intense meeting about the graduates. Then, there was the talk with Miss Hanako's friends, both before and after the graduation ceremony, and the conversation with Miss Satou's parents."
        n "I've been filling up the rest of my time writing and filing reports. Graduation day is always a bit busy for me. I'm still a bit behind on my reports, but I want to be home rather early today, so I convinced myself to shelf the workload that didn't have to be done today. In a way, I'll be working this evening as well."

        nvl hide dissolve

        scene black
        with locationchange

        "As I arrive at the parking lot near my apartment building, I experience a slight feeling of pride. That meeting today went very well—much better than I had anticipated. The school administration turned out to be impressed by my preparations and gave me the cooperation I asked for."
        "Better late than never. Now the only thing that's left to do is to speak with Miss Hanako."

        scene bg yumi_apartment_front
        with locationchange

        "As I take out my key to the front door, I realize I've made quite an exception myself in allowing my guest to stay here today."
        "I was a more than a little bit uncomfortable with it, realizing this is not something I ought to make a habit of, but drastic circumstances call for drastic measures, and I think I owed it to her."
        "Still, it'd be good if we could sort things out this evening, and she can sleep somewhere else. I've already been skirting the line of what's appropriate."

        scene bg yumi_entryway
        with locationchange

        pause 1.0

        # TODO change transition here
        show yumi_cat:
            truecenter
            ypos 0.6

        "I open the door to my apartment and smile as I'm being greeted by a soft meow from my companion."
        tay "Hello, Yuki-dear. Have you been a good kitten today?"

        hide yumi_cat

        "I kneel down and let the young Japanese Bobtail sniff my hand before gently stroking its chin and behind its ears. I take a mouse-shaped cat toy from my bag and toss it towards the far wall of the entryway area."
        "Yuki immediately turns her head and dashes after it, awkwardly pouncing on it as if it's a real-life prey. I chuckle at the endearing sight of her taking the toy in her mouth and walking back to me, dropping it in front of me as if it's a present."
        "If what I read is correct, playing fetch is only a fraction of the tricks this breed can learn. I just hope it'll still take a little while before she starts dragging formerly living animals in here as presents."
        tay "Good kitty. Have you kept an eye on Miss Hanako as I asked you to?"
        "In response, the young cat merely takes the toy in its mouth again and drops it on the floor once more, this time a little closer to me, as if wanting to remind me that this is the part where I take the toy and throw it away again."
        tay "I'll play fetch with you later, dear. Mommy's got some things to take care of first."
        "I get up and raise my voice a bit to announce my arrival."
        tay "Miss Hanako? I'm back. Would you like me to make you some tea?"
        "No response. That's a bit odd. I expected her to at least come out here and say hello. Is she still in a gloomy mood? Well, probably, but..."
        
        stop music fadeout 2.0

        "As I look around, I suddenly realize that there's something missing here. Something that was here when I left again this morning."
        tay "Miss Hanako!"

        play music music_rain fadein 2.0

        "Her shoes aren't in the place where she left them. Or anywhere else for that matter."

        # TODO add fast-paced transition here
        scene bg yumi_livingroom
        with locationchange

        "Completely forgetting to take off my own shoes, I hurry into my living room."
        "There's no one here."
        "How can this be?"
        tay "Miss Hanako?"
        "No answer."
        "What's going on?"
        "I told her to stay here this morning. Take some time to calm down and play with Yuki. Yet she's nowhere in sight."
        "I quickly search the other rooms of my home. Miss Hanako is nowhere to be found."
        "What's more—her suitcases are gone too. That means she's not taking a little stroll around the block. She didn't seem to be in the mood for one anyway."
        "I don't understand this."

        play sound sfx_phonedial
        
        pause 0.5

        "I quickly take out my cell phone and call Miss Hanako's number. The phone's turned off just like before."

        play sound sfx_phonedial

        pause 0.5

        "Starting to get a little worried, I quickly call the school."

        play sound sfx_phonepickup

        pause 0.5

        "Harada" "Good evening. Yamaku Academy administrative office, Mariko Harada speaking."
        tay "Good evening Miss Harada. This is Yumi Takawa speaking."
        "Harada" "Miss Takawa, what can I do for you?"
        tay "Miss Harada, I would like to make a request of you if it's not a problem."
        "Harada" "Of course, what is it you want me to do?"
        tay "I would like you to ask a few members of the nursing staff to go and look around a bit for a certain student. I would like to find out whether she's on campus or not."
        "Harada" "That's not a problem. And what if they find her?"
        tay "I'd just like to be notified. The girl's name is Hanako Ikezawa. She's a 3rd year, relatively tall, long dark hair, shy demeanor, wears a denim jacket and a dark hat... and she's a burn victim. Most of the nurses are probably familiar with her, seeing that she's lived on campus for three years."
        "Harada" "Ahm... Miss Takawa... If she's a 3rd year then doesn't that mean she's graduated today? Why would she still be on campus?"
        tay "The situation is a bit complicated, Miss Harada. You'll have to excuse me for leaving it at that."
        "Harada" "Alright then. I'll ask a few people. Do you have any suggestions on where to start?"
        "She can't be in her own dorm room, since she left the key in the dormkeeper's mailbox this morning, and I left it at the administration office before leaving the school grounds."
        tay "Hmmm... Start with the library if it's still open, the roof, and the classrooms. Ask the dorm keeper to drop by Miss Yamazaki's room. She's the only friend of Miss Ikezawa who's still living in the dorms. If she's not there, have a look around the running track, perhaps."
        "Harada" "Alright, we'll do our best."
        tay "Thank you, Miss Harada. I'm looking forward to hearing from you."

        scene black
        with locationchange

        "I hang up, give Yuki some of her favorite cat food, and absentmindedly get started on making dinner. It shouldn't take the nurses too long to search the spots I indicated."
        "Deep down, I don't even believe she's gone back to Yamaku at all. She can't use her dorm room anymore, so where would she stay? But I want to rule out the possibility. Of course, if she's not at school, then where could she have gone?"

        scene bg yumi_livingroom
        with locationchange

        play ambient sfx_phonering

        "I'm almost finished eating dinner when the phone rings. Could they have found her? I hurriedly pick up the phone."

        stop ambient

        tay "Good evening, Yumi Takawa speaking."
        pr "Good evening, Takawa."
        tay "Miss principal! This is an unexpected surprise."
        pr "I'm merely returning the favor."
        "I don't like the tone in her voice. She sounds upset about something. I wonder what this is about."
        tay "How can I be of help?"
        pr "I would really like to know what is going on here, Takawa. During the meeting this morning, you volunteered to have a follow-up talk with Ikezawa in Mutou's place."
        pr "We gave you the green light on that, as well as on your other proposals. And now, while I stopped by the administration office, I heard that you requested the patrolling nurses to search for this girl. What on earth is going on?"
        tay "I apologize, madam."
        pr "You didn't have that talk with Ikezawa after all?"
        tay "Please allow me to explain. Miss Ikezawa was actually waiting for me at the school gate when I arrived at work early this morning. She was set on leaving the school, and she asked me to present her friends with the graduation gifts she made for them."
        pr "She was leaving? Without picking up her diploma or attending the ceremony? Why was she so eager to leave?"
        tay "A minor misunderstanding with her friends combined with guilt and shame about not having passed her entrance exams. She's been under heavy emotional pressure lately, as I've mentioned this morning."
        pr "So you let her leave?"
        tay "I voiced my misgivings about it myself and tried to dissuade her from leaving, but I couldn't convince her to stay on the premises."
        tay "So I... drove her to my apartment and told her to stay there until I returned. We could then take our time and have a talk together about her future. That was my condition for me doing her the favor with the presents to her friends."
        pr "So that was why you were late at the meeting this morning?"
        tay "My apologies again for my tardiness, madam."
        "I really hope this morning didn't earn me any speeding tickets on top of the scolding I'm taking now."
        pr "Isn't taking a client home an inappropriate action for a therapist? Aren't you supposed to maintain—what do they call it—professional distance? You've literally taken your work home with you today."
        tay "It's not something I intend to make a habit out of, madam, but I had to think quickly this morning. I couldn't convince her to stay on the school grounds, but I couldn't just let her wander off either. I thought that giving her a bit of space would be beneficial and buy me the time I needed."

        nvl clear
        nvl show dissolve

        n "Though I suspect that easing my own conscience played a very large role as well. I felt I partially responsible for her state and may have gone too far in trying to make that up to her."
        n "{vspace=30}Not to mention the fact that the very idea of her walking away from Yamaku in a worse mental state than when she came, despite all the time and effort I put into her therapy, felt like the ultimate slap in the face."
        n "{vspace=30}I've accepted the fact that she'll still have baggage to sort out even after her graduation, but the thought of her leaving school in the condition she was in was something that my personal pride resisted with all its might."

        nvl hide dissolve

        pr "But something happened?"
        tay "When I came home an hour ago, I couldn't find her here. She appears to have left, but I have no idea when and where to."
        pr "Why would she do that?"
        tay "It's mostly guesswork on my part, but I think it's connected to her trust issues. She has difficulty trusting other people on a deeper level. She has to make a bigger effort than most to maintain her trust in others, and she's prone to lapses of faith during times of extreme stress."
        tay "It's a defense mechanism that developed during her elementary and middle school years."
        pr "But you still thought it was a good idea to leave her alone? I suppose you didn't anticipate this?"
        "That hurts. It's true, though. I should have anticipated the possibility of this happening, but I didn't. I suppose I deemed myself exempt because I was her therapist, rather than her friend."
        "But then again, didn't I cross that line today by sheltering her? Did I cause her to become suspicious of me? Did I try so hard to convince her that I was on her side, that she started doubting my sincerity? I really messed up this time."
        tay "I... have no excuse, madam."
        pr "Does the fact that she left mean that your proposal this morning is now moot?"
        tay "Not at all, madam! Let's not take any rash action! We should take a bit of time to wait things out."
        pr "According to the nurses you sent out to search the campus, she's not anywhere around here. They'll keep an eye out for her, but we can probably discount the possibility. Do you have any other idea where she could be?"
        tay "She might have contacted one of her friends after all."
        pr "Also people from school?"
        tay "Mister Nakai and Miss Inoue from class 3-3 and the Satou family. Their youngest daughter was class representative of class 3-2. The problem is that if we call them and she's not there, we might cause them quite a bit of distress."
        pr "I'm sorry, but did you mention the Satou family? That Satou family?"
        tay "If you are talking about the parents of Miss Lilly Satou of class 3-2 then yes, madam. They seem to have taken great interest in Miss Ikezawa's well-being lately."
        pr "This is a big problem, Takawa. Are you aware of Satou Medical Technology?"
        tay "They manufacture some of the equipment we use, don't they?"
        pr "Yes, which they provide us with for quite a low price too. They're actually also one of the school's financial benefactors."
        pr "Do you realize what would happen if we upset them and they pull part of the school's funding? That would be very bad. For all of us. This is quite a mess you've gotten us into, Takawa!"
        "Am I being thrown under the bus here? No, this is ridiculous. This whole situation is ridiculous. I'm getting a bit frustrated here. This isn't just my fault."
        tay "Miss Principal, I will not deny my part in all of this, but this situation could have been avoided if I had been given the guarantee I've been asking for. It was frustrating having to settle for pep talks that were barely registering anymore. We could have spared that girl some truly dreadful weeks."
        "My superior responds with a dismissive sigh."
        pr "You said before that you understood the school administration's policy and decision."
        tay "I'm afraid I still can't agree with it."
        pr "That isn't important right now, Takawa. Do you have any idea where Ikezawa could be?"
        tay "I... need to think about that. If I can figure out her train of thought, I might be able to come up with something."
        pr "I hope you'll do a better job at this than you did earlier today then. Don't make us lose face in front of our benefactors, Takawa."
        tay "No, madam. I'm sorry, madam. I'll keep you updated."
        pr "Please do. Good evening."
        "As I put down the receiver, I feel exhausted. Exhausted and irritated. I can't help but feel that this issue is being politicized."
        "Well, it's the principal's job to worry about our relations with our donors, but I still feel put off by the idea of Miss Hanako's situation suddenly being a matter of school-wide importance, just because a rich family took an interest in her. As if her well-being wasn't important before."
        "And then the matter of Miss Hanako's sudden disappearance. To be honest, I feel a bit betrayed. I've put so much effort into this. And now it's threatening to blow up in my face."
        "I rub my forehead to dull the throbbing sensation that started during my conversation with the principal. No point in getting angry. I must think."
        "Suddenly, my attention is drawn by something sticking out from under the couch."

        show lettertoyumi with displayitemshow

        pause 1.0

        show lettertoyumi with displayitem

        "I cleaned this place yesterday, so it's something that ended up there today. I kneel down, pull on it and find out it's a piece of paper. A piece of paper with tears and little bite marks in several places. I give my feline companion a scolding stare."
        tay "Bad kitten. This wasn't meant for you."
        "I reach into my bag to retrieve my reading glasses, but even without them I can tell that it's a letter, probably left on the low table near the couch before Yuki got hold of it."
        "As I start reading, I immediately see that it's a letter of thanks. The letter is longer than I thought, but its message can be summarized in a mere four words."

        show lettertoyumi with displayitemhide

        pause 1.0

        hide lettertoyumi with None

        "“Goodbye and thank you.”"

        play sound sfx_impact
        with vpunch

        "I shake my head and pound the nearby table with my hand in frustration, startling my furry roommate."
        tay "Miss Hanako, you foolish girl."
        "At least this rules out the possibility that she returned to the school. Could she have contacted one of her friends after all? I'm a bit afraid to approach them. What other possibilities are there?"
        "{i}Think like Miss Hanako. Think like Miss Hanako...{/i}"
        "She's a girl, not particularly strong, carrying a backpack and two heavy suitcases. She wouldn't just randomly start walking off, unless I'm really off the mark about her emotional situation."
        "There's a bus stop in front of the apartment building. She probably took a bus out of here."
        "Think like Miss Hanako. Think like Miss Hanako."

        scene bg yumi_busstop
        with locationchange

        "I leave my apartment and take a look at the bus stop. There's one on each side of the street. I look back at my apartment and notice that the caretaker's office is still occupied."
        tay "Hmmm..."

        scene bg yumi_apartment_front
        with locationchange

        "That man knows each of the tenants, and he might remember an unfamiliar person, particularly if said person was lugging a lot of baggage around."
        "I make my way to the office and gently knock on the window. The middle-aged caretaker opens the door and bows politely."
        "Caretaker" "Good evening, Miss Takawa."
        "I do my best to put on my most convincing smile."
        tay "Good evening, Mister Kondo. May I ask you a question please?"
        "Caretaker" "Of course."
        tay "Have you been here all day?"
        "Caretaker" "Most of the day. Did something happen?"
        tay "I was wondering if you've seen a girl leave the building today. She's 18 years old, has long dark hair, and was carrying a backpack and two suitcases."
        "Caretaker" "Oh yes, I remember her. I greeted her, but she kind of shied away. Seemed a bit nervous. She was heading for the bus stop."
        tay "Do you remember when exactly you saw her and where she was headed?"
        "Caretaker" "It was during my lunch break, so it had to be close to one o' clock, give or take a few minutes. I saw her get on the bus at the bus stop on this side of the road."
        tay "Thank you, Mister Kondo. You've been of great help to me."
        "Caretaker" "Anytime, Miss Takawa."

        scene bg yumi_busstop
        with locationchange

        "I walk back towards the bus stop, wondering if this information is really going to be of use to me. I can probably pinpoint where she's headed now, but I still won't know where she got off."
        "Maybe I could call the bus company and ask who the driver of that particular bus was. Would he even remember her, let alone remember where she got off the bus? Probably not."
        "I take a look at the schedule on the bus stop in search of the bus that stopped here at one. I sigh loudly when I see what bus she must have taken."
        "That line only makes one more stop and then it goes directly to the train station."
        "I could check out that last stop, but I doubt it'll do me much good."
        "Goodbye and thank you, indeed."
        tay "Miss Hanako, you foolish, foolish girl..."

        stop music fadeout 2.0

        scene black
        with Dissolve(2.0)

        if _in_replay:
            return

    return

