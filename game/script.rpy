label start:
    call screen start

screen start:
    imagebutton:
        auto "chapter/ch1_%s.png"
        action Jump("ch1_start")
        pos(450, 80)
        xysize(1177,200)

    imagebutton:
        auto "chapter/ch1_q_%s.png"
        action Jump("ch1_start")
        pos(450, 80)
        xysize(1177,200)

    imagebutton:
        auto "chapter/ch2_%s.png"
        action Jump("ch2_start")
        pos(450, 400)
        xysize(1177,200)
        sensitive persistent.ch1 == True   

    imagebutton:
        auto "chapter/ch2_q_%s.png"
        action Jump("ch2_start")
        pos(450, 80)
        xysize(1177,200)

    imagebutton:
        auto "chapter/ch3_%s.png"
        action Jump("ch3_start")
        pos(450, 800)
        sensitive persistent.ch2 == True 
        xysize(1177,200)

    imagebutton:
        auto "chapter/ch3_q_%s.png"
        action Jump("ch1_start")
        pos(450, 80)
        xysize(1177,200)
  

