define Narrator = Character(" ")

label ch2_start:
    
    Narrator "Plant life in the Cretaceous was different from what it is today."

    Narrator "Since there was barely any ice in the Cretaceous, rainforests were able to grow near the poles."

    Narrator "But unlike the rainforest in North America’s Pacific Northwest."

    Narrator "Each winter the Cretaceous polar forest would have had to survive four months of the year living in the total darkness of polar night."

    Narrator "What do you think makes up the most of all plant life?"
        
    menu: 
        "Angiosperms":
        
            jump ch2_c1

        "Gymnosperms":
            jump ch2_c2

        "Thallophyta":
            jump ch2_c2

        "Pteridophyta":
            jump ch2_c2

    return

label ch2_c1:
    "That's correct!"
    jump ch2_2

label ch2_c2:
    "Incorrect."

    jump ch2_2

label ch2_2:

    Narrator "Today, 90%% of plants are flowering plants, known as angiosperms." 

    Narrator "The origin of flowering plants goes back as far as the Triassic Period"

    Narrator "Though there was not much evidence of them at the start of the Cretaceous period."

    Narrator "But by the end of the period, angiosperms are the most prominent part."

    Narrator "Insect pollination happens earlier on in the Jurassic with gymnosperms which is a group of seed-producing plants."

    Narrator "But it becomes much bigger with the flowering plants."

    Narrator "Most of the insects are just as big as the dinosaurs in this period."

    Narrator "But why is that?"

    menu:
        "A. Abundance of food and CO2":
            jump ch2_2c2

        "B. the evolutionary arms race": 
            jump ch2_2c2

        "C. The lack of predators":
            jump ch2_2c2    

        "D. A and B":    
            jump ch2_2c1

        "E. A and C": 
            jump ch2_2c2

        "F. All of the above":
            jump ch2_2c2       
      
label ch2_2c1:
    Narrator "Correct!"
    jump ch2_3

label ch2_2c2:   
    Narrator "Not right."
    jump ch2_3

label ch2_3:    

    Narrator "There were theories that suggest the abundance of food and CO2."

    Narrator "While others suggest the evolutionary arms race, where prey grew larger to avoid predators, forcing predators to grow larger in turn."

    Narrator "Since big prey animals couldn’t run they had to find other ways to defend themselves."

    Narrator "Such as the largest recorded dinosaur, the Titanosaurus, which belonged to a group of Sauropod dinosaurs."

    Narrator "Let’s go over the three major group of dinosaurs in this period."

    Narrator "The first is Theropods are carnivorous dinosaurs of a group whose members were typically bipedal and ranged from small and delicately built to very large."

    Narrator "They are also characterized by hollow bones and three toes and claws on each limb."

    Narrator "This group includes the famous Tyrannosaurids such as the Tyrannosaurus, Tarbosaurus, Albertosaurus and Dromaesaurids."

    Narrator "The second is Ornithischians of mainly herbivorous dinosaurs characterized by a pelvic structure superficially similar to that of birds."

    Narrator "The name Ornithischia, or bird-hipped which has several distinct groups."

    Narrator "Ceratopsians, such as Triceratops, are known for their horns, parrot-like beaks, and large frills at the back of their skulls."

    Narrator "Which may have been used for protection or display."

    Narrator "Hadrosaurs, also called “duck-billed dinosaurs,” include Edmontosaurus and Shantungosaurus."

    Narrator "They were known for their flat snouts and ability to chew tough plant material."

    Narrator "Ankylosaurs, like Ankylosaurus and Saichania, were heavily armored dinosaurs with bony plates and often a clubbed tail used for defense."

    Narrator "Pachycephalosaurs, such as Pachycephalosaurus and Stegoceras, are recognized for their thick, dome-shaped skulls."

    Narrator "Which may have been used in head-butting behavior."

    Narrator "Lastly is Sauropods another herbivorous group of dinosaurs." 
    
    Narrator "are characterized by having very long necks, long tails, small heads, and four thick, pillar-like legs."

    Narrator " They are notable for the enormous sizes attained by some species"
    $persistent.ch2=True

    return