define Narrator = Character(" ")

label ch3_start:

    Narrator "The end of the Cretaceous Period is marked by one of the most important events in Earth’s history—the Cretaceous–Paleogene extinction event."

    Narrator "This event happened around 66 million years ago and caused the extinction of about 75%% of all species on Earth, including all non-avian dinosaurs."

    Narrator "But what exactly caused this mass extinction?"

    Narrator "Scientists believe that a massive asteroid struck the Earth near present-day Mexico, forming the Chicxulub Crater."

    Narrator "This impact released an enormous amount of energy, far greater than millions of nuclear bombs."

    Narrator "As a result, it caused Huge wildfires to spread across the land, Massive tsunamis to form in the oceans, and Dust and debris to be thrown into the atmosphere"

    Narrator "This debris blocked sunlight, causing darkness that lasted for months or even years."

    Narrator "Without sunlight, plants could not perform photosynthesis, leading to the collapse of food chains."

    Narrator "So, what happened when sunlight was blocked?"

    menu: 
        "Oxygen Became Toxic":
        
            jump ch3_c2

        "The World Froze":
            jump ch3_c2

        "Food Chain Collapse":
            jump ch3_c2

        "Ocean Levels got Lower":
            jump ch3_c2

    return

label ch3_c1:
    Narrator "Correct!, without sunlight, plants die, and food chains collapse."

    jump ch3_2

label ch3_c2:
    Narrator "That’s incorrect; blocking sunlight caused plants to die and disrupted the entire food chain."

    jump ch3_2

label ch3_2:    
    Narrator "In addition to the asteroid impact, scientists also suggest that volcanic activity may have contributed to the extinction."

    Narrator "Large volcanic eruptions released gases that changed the climate, making conditions even more difficult for life to survive."

    Narrator "So, what are the two main factors believed to have caused the extinction?"

    menu:
        "Earthquakes and Floods":
        
            jump ch3_2c2

        "Asteroid Impact and Volcanic Activity":
            jump ch3_2c1

        "Disease and Predators":
            jump ch3_2c2

        "Ice Age and Storms":
            jump ch3_2c2

    return

label ch3_2c1:
    Narrator "Correct, both an asteroid impact and volcanic activity contributed to the extinction."
    jump ch3_3

label ch3_2c2:
    Narrator "Not quite, the extinction was mainly caused by an asteroid impact along with volcanic activity."
    jump ch3_3
    
label ch3_3:

    Narrator "Despite this massive extinction, not all life disappeared."

    Narrator "Some animals survived, including: Small mammals, Birds, Reptiles, and amphibians"

    Narrator "These surviving species later evolved and adapted to the new environment."

    Narrator "So, which group survived and later became dominant?"
    
    menu: 
        "Dinosaurs":
            jump ch3_3c2

        "Mammals":
            jump ch3_3c1

        "Marine reptiles":
            jump ch3_3c2

        "Ammonites":
            jump ch3_3c2

    return

label ch3_3c1:
    Narrator "That’s right, mammals survived and later became dominant."
label ch3_3c2:
    Narrator "That’s incorrect; mammals were among the survivors and later became dominant."

label ch3_end:
    $persistent.ch3=True

    
    return