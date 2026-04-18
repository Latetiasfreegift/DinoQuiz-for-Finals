define Narrator = Character(" ")

define config.default_music_volume = 20
image bg J1 = "images/ch1/Jurassic-S1.png"

image bg ch1_image2 = "images/ch1/ch1_2.png"

image bg ch1_image3 = "images/ch1/ch1_3.png"

image bg ch1_image4 = "images/ch1/ch1_4.png"

image bg ch1_image5 = "images/ch1/ch1_5.png"

image bg ch1_image6 = "images/ch1/ch1_6.png"

label ch1_start:

    play music "LCB_S1"

    scene bg J1

    Narrator "The Jurassic Period, hailed as the “golden age of dinosaurs,” was a time when these reptiles roamed the Earth."

    Narrator "So, how did these dominant creatures die out, although it may be a bit murky?"
    
    scene bg ch1_image2

    Narrator "Fossil records do tell us that there was significant fauna turnover, with the emergence of diverse new species and the decline of others."
    
    scene bg ch1_image2

    Narrator "Such as the Stegosaurus, which went extinct in North America but continued in Europe."

    scene bg ch1_image3

    Narrator "The Jurassic didn’t end with a dramatic extinction event but with a slow transition into the Cretaceous Period."

    scene bg ch1_image4

    Narrator "In geological time, it was the last and longest period of the Mesozoic Era and Phanerozoic Eon. Which started from 145 million years ago and ended 66 million years ago."
    
    menu: 
        "Dinosaurs":
        
            jump ch1_2

        "Plants":
            jump ch1_2

        "Reptiles":
            jump ch1_2

        "The extinction event":
            jump ch1_2

    return

label ch1_2:
    Narrator "Actually, all of those are actually correct." 
    
    Narrator "This period featured diverse reptiles and dinosaurs." 
    
    Narrator "As well as the first ever watering of plants, and the death of all dinosaurs." 
    
    Narrator "The name Cretaceous is derived from the Latin word creta, which means “chalk”, and was proposed by J.B.J Omalious d’Halloy in 1822." 
    
    Narrator "So what was life like back then? The Earth used to be a single landmass, a supercontinent called…" 
    
    scene bg ch1_image6


    menu: 
        "Laurasia":
        
            jump ch1_c2

        "Pangea":
            jump ch1_c1

        "Gondwana":
            jump ch1_c2

        "Panthalassa":
            jump ch1_c2

    return

label ch1_c1:
    Narrator "That's correct"

    jump ch1_3

label ch1_c2:
    Narrator "Well, that’s incorrect;" 

    jump ch1_3

label ch1_3:
    Narrator "it was called the Pangea, which was surrounded by a vast sea called Panthalassa." 
    
    Narrator "By the time the Cretaceous rolled around, it split into two." 
    
    Narrator "The northern half is called Laurasia, and the southern half is called Gondwana."

    Narrator "Both separated by the Tethys Sea." 

    Narrator "As the continents shifted apart, it moved closer to the position that it is today." 

    Narrator "The climate was much warmer, and there was little to no ice in the North or South Pole." 

    Narrator "Additionally, the sea levels were much higher by 170 meters than what it is today." 
    
    Narrator "Shallow seas divided continents; for example, the Western Interior Seaway split North America into two landmasses."

    Narrator "The largest was more than 3,000 kilometres long, almost 1,000 kilometres wide, and 760 metres deep."

    Narrator "This period is split into two parts called epochs." 

    Narrator "The early epoch lasted from 145 to 100.5 million years ago."

    Narrator "While the late epoch lasted from 100.5 to 66 million years ago."
    $persistent.ch1=True

    return