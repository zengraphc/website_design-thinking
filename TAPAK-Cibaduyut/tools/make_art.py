# -*- coding: utf-8 -*-
"""Generate editorial product illustrations for TAPAK Cibaduyut.

Each illustration is a self-contained SVG (900x1100) with a warm studio
backdrop, a hand-drawn-feeling shoe silhouette and soft shadows.
Run from the project root:  python tools/make_art.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "products"
OUT.mkdir(parents=True, exist_ok=True)

PAPER = "#F1EBDD"


def shoe_sneaker(leather, leather_dark, accent, sole, sole_dark, lace="#F6F1E4"):
    return f"""
    <g class="shoe">
      <path d="M140,788 C136,744 148,700 176,668 C198,644 208,612 212,580
               C216,546 242,524 274,527 C300,530 318,548 324,574
               C334,558 348,544 366,542 C390,572 414,600 446,620
               C484,644 536,660 592,672 C654,685 720,710 764,758
               C780,776 786,790 780,798 L140,798 Z"
            fill="url(#leather)" stroke="{leather_dark}" stroke-width="3"/>
      <path d="M176,668 C198,644 208,612 212,580 C216,546 242,524 274,527
               C300,530 318,548 324,574 C310,560 288,552 270,554
               C242,558 228,580 224,606 C218,642 204,672 186,696 Z"
            fill="{leather_dark}" opacity=".38"/>
      <path d="M240,570 C258,550 290,550 308,570 C314,578 320,586 324,594
               C304,600 276,594 256,584 C246,579 240,575 240,570 Z"
            fill="#241d18" opacity=".78"/>
      <path d="M212,580 C226,552 258,540 286,546 C306,550 318,562 324,578"
            fill="none" stroke="{leather_dark}" stroke-width="9" stroke-linecap="round" opacity=".55"/>
      <path d="M324,574 C334,558 348,544 366,542 C382,562 396,580 410,596
               C390,590 370,578 356,568 C344,562 332,568 324,574 Z"
            fill="{leather_dark}" opacity=".55"/>
      <path d="M600,680 C622,710 640,750 650,798" fill="none"
            stroke="{leather_dark}" stroke-width="2.4" stroke-dasharray="4 7" stroke-linecap="round" opacity=".75"/>
      <path d="M190,690 C202,724 208,760 210,798" fill="none"
            stroke="{leather_dark}" stroke-width="2.2" stroke-dasharray="4 7" stroke-linecap="round" opacity=".6"/>
      <path d="M760,758 C770,770 776,784 772,795" fill="none"
            stroke="#ffffff" stroke-width="2.2" stroke-dasharray="4 7" opacity=".28"/>
      <g stroke="{lace}" stroke-width="7" stroke-linecap="round" fill="none">
        <path d="M372,572 C384,590 400,608 416,622"/>
        <path d="M398,592 C410,608 426,624 440,638"/>
        <path d="M424,612 C438,626 452,640 464,652"/>
        <path d="M450,632 C462,644 474,654 484,662"/>
      </g>
      <g fill="{leather_dark}">
        <circle cx="368" cy="568" r="4.6"/><circle cx="394" cy="588" r="4.6"/>
        <circle cx="420" cy="608" r="4.6"/><circle cx="446" cy="628" r="4.6"/>
        <circle cx="380" cy="608" r="4.2"/><circle cx="406" cy="626" r="4.2"/>
        <circle cx="432" cy="644" r="4.2"/><circle cx="458" cy="660" r="4.2"/>
      </g>
      <path d="M140,795 C122,814 128,842 152,852 C300,866 620,864 742,852
               C772,848 786,830 780,808 L776,796 Z" fill="{sole}"/>
      <path d="M140,795 L780,798 L780,812 C700,822 300,824 140,812 Z"
            fill="{sole_dark}" opacity=".42"/>
      <path d="M152,852 C300,866 620,864 742,852" fill="none"
            stroke="{sole_dark}" stroke-width="3" opacity=".55"/>
      <g stroke="{sole_dark}" stroke-width="3" opacity=".4">
        <path d="M196,842 L202,860"/><path d="M262,846 L266,864"/>
        <path d="M330,848 L332,866"/><path d="M398,849 L398,867"/>
        <path d="M466,849 L466,867"/><path d="M534,848 L532,866"/>
        <path d="M602,847 L598,865"/><path d="M670,844 L664,862"/>
      </g>
      <path d="M140,795 C122,814 128,842 152,852" fill="none" stroke="{leather_dark}" stroke-width="2" opacity=".35"/>
      <path d="M212,580 C226,552 258,540 286,546" fill="none" stroke="#ffffff" stroke-width="2" opacity=".25"/>
      <path d="M188,700 C240,684 300,690 348,712" fill="none" stroke="{accent}" stroke-width="4" opacity=".4"/>
    </g>
    """


def shoe_slipon(leather, leather_dark, accent, sole, sole_dark):
    return f"""
    <g class="shoe">
      <path d="M140,788 C136,744 148,700 176,668 C198,644 208,612 212,580
               C218,548 246,528 278,532 C306,536 324,556 330,584
               C366,580 408,600 446,624 C486,650 538,664 594,674
               C656,686 720,712 764,760 C780,778 786,790 780,798 L140,798 Z"
            fill="url(#leather)" stroke="{leather_dark}" stroke-width="3"/>
      <path d="M176,668 C198,644 208,612 212,580 C218,548 246,528 278,532
               C306,536 324,556 330,584 C304,576 278,580 258,596
               C238,612 226,640 220,670 Z" fill="{leather_dark}" opacity=".35"/>
      <path d="M326,570 C344,548 372,548 390,570 C398,582 396,600 384,614
               C368,620 348,612 338,596 C332,586 328,578 326,570 Z"
            fill="{sole_dark}" opacity=".82"/>
      <g stroke="{sole_dark}" stroke-width="2" opacity=".55">
        <path d="M340,562 L354,606"/><path d="M352,556 L366,600"/>
        <path d="M364,554 L378,596"/>
      </g>
      <path d="M212,580 C232,554 264,542 292,550" fill="none" stroke="{leather_dark}"
            stroke-width="8" stroke-linecap="round" opacity=".45"/>
      <path d="M600,682 C622,714 640,754 650,798" fill="none" stroke="{leather_dark}"
            stroke-width="2.2" stroke-dasharray="4 7" opacity=".55"/>
      <path d="M190,690 C202,724 208,760 210,798" fill="none" stroke="{leather_dark}"
            stroke-width="2.2" stroke-dasharray="4 7" opacity=".45"/>
      <path d="M312,540 C340,532 368,538 386,556" fill="none" stroke="{accent}"
            stroke-width="3" stroke-dasharray="3 6" opacity=".7"/>
      <path d="M140,795 C120,818 126,846 152,856 C300,870 620,868 742,856
               C774,852 788,832 782,808 L776,796 Z" fill="{sole}"/>
      <path d="M140,795 L780,798 L782,818 C700,830 300,832 140,818 Z" fill="{sole_dark}" opacity=".3"/>
      <g stroke="{sole_dark}" stroke-width="4" opacity=".35">
        <path d="M190,850 L196,868"/><path d="M270,854 L272,872"/>
        <path d="M350,856 L350,874"/><path d="M430,856 L430,874"/>
        <path d="M510,855 L510,873"/><path d="M590,852 L588,870"/>
        <path d="M670,848 L666,866"/>
      </g>
    </g>
    """


def shoe_derby(leather, leather_dark, accent, sole, sole_dark, brogue=False):
    details = ""
    if brogue:
        details = f"""
        <path d="M588,704 C608,730 622,762 630,798" fill="none" stroke="{leather_dark}"
              stroke-width="2" stroke-dasharray="3 6" opacity=".7"/>
        <path d="M540,700 C560,686 590,686 612,696" fill="none" stroke="{leather_dark}"
              stroke-width="2" stroke-dasharray="3 6" opacity=".55"/>
        <path d="M470,678 C500,672 532,680 556,694" fill="none" stroke="{leather_dark}"
              stroke-width="2" stroke-dasharray="3 6" opacity=".45"/>
        <g fill="{leather_dark}" opacity=".55">
          <circle cx="556" cy="688" r="2.6"/><circle cx="572" cy="686" r="2.6"/>
          <circle cx="588" cy="688" r="2.6"/><circle cx="604" cy="694" r="2.6"/>
          <circle cx="618" cy="704" r="2.6"/><circle cx="628" cy="718" r="2.6"/>
          <circle cx="636" cy="734" r="2.6"/><circle cx="642" cy="752" r="2.6"/>
          <circle cx="646" cy="770" r="2.6"/><circle cx="648" cy="788" r="2.6"/>
          <circle cx="530" cy="696" r="2.6"/><circle cx="512" cy="700" r="2.6"/>
          <circle cx="494" cy="702" r="2.6"/><circle cx="476" cy="700" r="2.6"/>
        </g>
        """
    else:
        details = f"""
        <path d="M600,700 C616,728 628,762 634,798" fill="none" stroke="{leather_dark}"
              stroke-width="2.2" stroke-dasharray="4 7" opacity=".6"/>
        """
    return f"""
    <g class="shoe">
      <path d="M140,790 C138,742 150,698 178,670 C200,648 214,620 220,590
               C228,558 254,544 282,552 C304,558 322,576 334,594
               C346,580 360,572 376,578 C398,606 424,632 452,652
               C488,676 542,690 598,700 C660,710 722,736 764,780
               C776,792 778,798 774,800 L140,800 Z"
            fill="url(#leather)" stroke="{leather_dark}" stroke-width="3"/>
      <path d="M178,670 C200,648 214,620 220,590 C228,558 254,544 282,552
               C304,558 322,576 334,594 C310,584 288,586 268,598
               C244,614 230,646 222,680 Z" fill="{leather_dark}" opacity=".32"/>
      <path d="M238,578 C256,560 282,558 300,570 C312,578 324,588 334,594
               C314,600 288,596 268,588 C254,582 244,580 238,578 Z"
            fill="#221b16" opacity=".72"/>
      <path d="M334,594 C360,600 386,620 410,644 C390,652 368,648 350,638
               C340,620 334,606 334,594 Z" fill="{leather_dark}" opacity=".5"/>
      <path d="M220,590 C232,564 258,554 284,560" fill="none" stroke="{leather_dark}"
            stroke-width="7" stroke-linecap="round" opacity=".35"/>
      <g stroke="#F4EEE0" stroke-width="5.5" stroke-linecap="round" fill="none">
        <path d="M348,600 C362,614 378,628 394,640"/>
        <path d="M368,592 C382,606 396,620 410,630"/>
        <path d="M390,588 C402,600 414,612 426,622"/>
      </g>
      <g fill="{leather_dark}">
        <circle cx="344" cy="596" r="4"/><circle cx="366" cy="588" r="4"/>
        <circle cx="388" cy="584" r="4"/>
        <circle cx="356" cy="620" r="4"/><circle cx="378" cy="616" r="4"/>
        <circle cx="400" cy="614" r="4"/>
      </g>
      {details}
      <path d="M140,798 C124,808 120,824 128,834 L150,844 L762,848
               C782,846 788,832 784,818 L778,798 Z" fill="{sole}"/>
      <path d="M150,844 L306,846 L302,870 L154,866 Z" fill="{sole_dark}"/>
      <path d="M140,806 C300,814 600,816 776,806" fill="none" stroke="{accent}"
            stroke-width="2" stroke-dasharray="3 6" opacity=".8"/>
      <path d="M150,844 L306,846" fill="none" stroke="{sole_dark}" stroke-width="2" opacity=".4"/>
      <path d="M190,690 C202,724 208,760 210,798" fill="none" stroke="{leather_dark}"
            stroke-width="2.2" stroke-dasharray="4 7" opacity=".5"/>
      <path d="M180,672 C200,650 214,622 220,592" fill="none" stroke="#ffffff"
            stroke-width="2" opacity=".22"/>
    </g>
    """


def shoe_loafer(leather, leather_dark, accent, sole, sole_dark, mary_jane=False):
    heel = ""
    strap = ""
    if mary_jane:
        strap = f"""
        <path d="M332,620 C366,600 408,606 438,632 L428,662 C398,640 360,634 330,650 Z"
              fill="{leather_dark}" opacity=".8"/>
        <rect x="430" y="636" width="16" height="22" rx="4" fill="{accent}"/>
        <rect x="434" y="640" width="8" height="14" rx="2" fill="{leather_dark}" opacity=".6"/>
        <path d="M210,760 L214,716" stroke="{leather_dark}" stroke-width="2" stroke-dasharray="3 6" opacity=".5"/>
        """
        heel = f"""
        <path d="M150,842 L268,844 L264,876 L154,872 Z" fill="{sole_dark}"/>
        """
    else:
        strap = f"""
        <path d="M330,632 C368,614 410,620 444,648 L432,682 C398,658 360,652 328,666 Z"
              fill="{leather_dark}" opacity=".72"/>
        <path d="M350,646 C382,634 414,640 436,658" fill="none" stroke="{accent}"
              stroke-width="3" opacity=".55"/>
        <path d="M376,642 L390,672" stroke="{leather_dark}" stroke-width="3" opacity=".55"/>
        """
    return f"""
    <g class="shoe">
      <path d="M140,790 C138,742 150,698 178,670 C200,648 214,620 220,590
               C226,560 250,546 280,550 C306,554 326,574 336,600
               C374,594 414,614 452,640 C492,668 546,684 604,694
               C664,704 724,732 764,776 C776,790 778,798 774,800 L140,800 Z"
            fill="url(#leather)" stroke="{leather_dark}" stroke-width="3"/>
      <path d="M178,670 C200,648 214,620 220,590 C226,560 250,546 280,550
               C306,554 326,574 336,600 C310,592 288,598 270,614
               C248,634 234,660 226,686 Z" fill="{leather_dark}" opacity=".32"/>
      <path d="M238,578 C256,562 282,562 300,576 C312,586 324,594 334,600
               C314,606 288,602 268,592 C254,586 244,582 238,578 Z"
            fill="#221b16" opacity=".72"/>
      <path d="M220,590 C232,566 256,554 282,562" fill="none" stroke="{leather_dark}"
            stroke-width="7" stroke-linecap="round" opacity=".35"/>
      {strap}
      <path d="M600,702 C618,730 632,764 640,798" fill="none" stroke="{leather_dark}"
            stroke-width="2.2" stroke-dasharray="4 7" opacity=".55"/>
      <path d="M190,690 C202,724 208,760 210,798" fill="none" stroke="{leather_dark}"
            stroke-width="2.2" stroke-dasharray="4 7" opacity=".45"/>
      <path d="M530,692 C556,686 586,690 610,702" fill="none" stroke="{accent}"
            stroke-width="3" opacity=".45"/>
      <path d="M140,798 C124,808 120,824 128,834 L150,844 L762,848
               C782,846 788,832 784,818 L778,798 Z" fill="{sole}"/>
      {heel}
      <path d="M140,806 C300,814 600,816 776,806" fill="none" stroke="{accent}"
            stroke-width="2" stroke-dasharray="3 6" opacity=".8"/>
      <path d="M180,672 C200,650 214,622 220,592" fill="none" stroke="#ffffff"
            stroke-width="2" opacity=".2"/>
    </g>
    """


def shoe_boot(leather, leather_dark, accent, sole, sole_dark, work=False):
    if work:
        shaft_details = f"""
        <path d="M300,570 L316,462" stroke="{leather_dark}" stroke-width="3" opacity=".55"/>
        <path d="M268,560 L286,452" stroke="{leather_dark}" stroke-width="2" stroke-dasharray="4 7" opacity=".4"/>
        <g fill="{leather_dark}">
          <circle cx="300" cy="500" r="5"/><circle cx="276" cy="506" r="5"/>
          <circle cx="302" cy="524" r="5"/><circle cx="278" cy="530" r="5"/>
          <circle cx="304" cy="548" r="5"/><circle cx="280" cy="554" r="5"/>
        </g>
        <g stroke="#F1E9D8" stroke-width="5" stroke-linecap="round" fill="none">
          <path d="M276,506 C288,510 296,514 300,518"/>
          <path d="M302,524 C294,530 286,534 278,538"/>
          <path d="M280,554 C290,558 298,562 304,566"/>
        </g>
        <path d="M190,470 C196,430 220,406 250,404 C280,402 300,424 304,458"
              fill="none" stroke="{leather_dark}" stroke-width="10" stroke-linecap="round" opacity=".55"/>
        """
        toe = f"""
        <path d="M560,704 C592,730 614,762 626,798 L690,800 C680,760 660,724 632,696 Z"
              fill="{leather_dark}" opacity=".32"/>
        <path d="M560,704 C592,730 616,764 628,798" fill="none" stroke="{leather_dark}"
              stroke-width="2.4" stroke-dasharray="4 7" opacity=".7"/>
        """
        sole_extra = f"""
        <path d="M150,846 L760,850 L760,862 C700,870 300,872 150,858 Z" fill="{sole}" opacity=".9"/>
        <g fill="{sole_dark}" opacity=".75">
          <rect x="170" y="858" width="42" height="18" rx="4"/><rect x="236" y="860" width="42" height="18" rx="4"/>
          <rect x="302" y="861" width="42" height="18" rx="4"/><rect x="368" y="861" width="42" height="18" rx="4"/>
          <rect x="434" y="861" width="42" height="18" rx="4"/><rect x="500" y="860" width="42" height="18" rx="4"/>
          <rect x="566" y="858" width="42" height="18" rx="4"/><rect x="632" y="855" width="42" height="18" rx="4"/>
        </g>
        """
        extra = f"""
        <path d="M236,712 C280,690 334,700 370,732" fill="none" stroke="{accent}"
              stroke-width="3.5" opacity=".4"/>
        """
    else:
        shaft_details = f"""
        <path d="M226,566 C238,516 242,474 240,446 L286,438 C292,478 294,522 300,566
                 C286,588 250,592 226,566 Z" fill="{sole_dark}" opacity=".85"/>
        <g stroke="{leather_dark}" stroke-width="2.4" opacity=".55">
          <path d="M246,460 L254,570"/><path d="M262,452 L270,576"/>
          <path d="M278,446 L286,570"/>
        </g>
        <path d="M226,566 C238,516 242,474 240,446" fill="none" stroke="{leather_dark}"
              stroke-width="4" opacity=".5"/>
        <path d="M300,566 C292,516 292,474 286,438" fill="none" stroke="{leather_dark}"
              stroke-width="4" opacity=".5"/>
        <path d="M216,414 C230,400 248,396 262,404 L258,394 C244,384 224,390 212,402 Z"
              fill="{leather_dark}" opacity=".85"/>
        """
        toe = f"""
        <path d="M600,700 C618,728 632,762 640,798" fill="none" stroke="{leather_dark}"
              stroke-width="2.2" stroke-dasharray="4 7" opacity=".55"/>
        """
        sole_extra = f"""
        <path d="M150,844 L300,846 L296,872 L154,868 Z" fill="{sole_dark}"/>
        <path d="M150,844 L300,846" fill="none" stroke="{leather_dark}" stroke-width="2" opacity=".4"/>
        """
        extra = f"""
        <path d="M540,692 C566,686 594,692 616,706" fill="none" stroke="{accent}"
              stroke-width="3" opacity=".45"/>
        """
    return f"""
    <g class="shoe">
      <path d="M140,795 C136,745 148,700 172,670 C192,645 202,610 204,570
               L200,470 C198,438 216,416 244,414 C270,412 288,430 292,458
               L300,570 C306,600 326,622 354,640 C390,664 444,680 500,690
               C564,702 624,718 674,748 C724,778 760,794 774,798 L140,798 Z"
            fill="url(#leather)" stroke="{leather_dark}" stroke-width="3"/>
      <path d="M172,670 C192,645 202,610 204,570 L200,470 C198,438 216,416 244,414
               C270,412 288,430 292,458 L300,570 C296,540 286,520 270,514
               C246,504 226,518 220,548 L210,670 Z" fill="{leather_dark}" opacity=".28"/>
      <path d="M204,570 C210,596 226,614 244,626 C252,598 252,566 248,540
               C244,514 226,500 208,508 Z" fill="#241d18" opacity=".55"/>
      <path d="M208,508 C224,512 240,528 248,548" fill="none" stroke="{leather_dark}"
            stroke-width="8" stroke-linecap="round" opacity=".5"/>
      {shaft_details}
      {toe}
      {extra}
      <path d="M140,795 C122,814 128,842 152,852 L750,856 C776,854 788,838 782,816 L778,796 Z" fill="{sole}"/>
      <path d="M140,795 L780,798 L780,812 C700,822 300,824 140,812 Z" fill="{sole_dark}" opacity=".4"/>
      {sole_extra}
      <path d="M190,690 C200,724 206,762 208,798" fill="none" stroke="{leather_dark}"
            stroke-width="2.2" stroke-dasharray="4 7" opacity=".5"/>
      <path d="M172,670 C192,645 202,610 204,570" fill="none" stroke="#ffffff"
            stroke-width="2" opacity=".2"/>
    </g>
    """


SCENES = {
    "priangan-low": {
        "bg": "#E9E2D2", "halo": "#D9D2BE", "ink": "#3C4438",
        "leather": ("#EFE8D8", "#C9BEA8", "#B45B3B", "#C99A5B", "#8C6435"),
        "builder": shoe_sneaker,
        "alt": "Sneaker kulit ivory Priangan Low dengan sol karet gum",
    },
    "lodaya-derby": {
        "bg": "#E8DDCB", "halo": "#DCCCB4", "ink": "#40342A",
        "leather": ("#7C4A2D", "#4B2A18", "#2E4A39", "#3A2A20", "#241A13"),
        "builder": shoe_derby,
        "alt": "Sepatu derby kulit cokelat Lodaya dengan tali",
    },
    "cikapundung-loafer": {
        "bg": "#E3E0D6", "halo": "#D3CFC1", "ink": "#2D342E",
        "leather": ("#2C2B28", "#151513", "#B08D57", "#2A2622", "#171512"),
        "builder": shoe_loafer,
        "alt": "Loafer kulit hitam Cikapundung dengan strap penny",
    },
    "tangkuban-boot": {
        "bg": "#EADCC5", "halo": "#DDCAB0", "ink": "#453729",
        "leather": ("#B48355", "#7E5531", "#3E5138", "#5C3E28", "#392718"),
        "builder": shoe_boot,
        "alt": "Chelsea boot suede tan Tangkuban dengan panel elastis",
    },
    "sariater-slipon": {
        "bg": "#DEE4D6", "halo": "#CBD5C1", "ink": "#33402F",
        "leather": ("#59684B", "#38462E", "#C0763F", "#E4DCC9", "#B8AD92"),
        "builder": shoe_slipon,
        "alt": "Sepatu slip-on kulit olive Sari Ater dengan sol krem",
    },
    "braga-oxford": {
        "bg": "#EADBD4", "halo": "#DEC7BE", "ink": "#452B2A",
        "leather": ("#6E2F35", "#431A20", "#C0904C", "#3B2020", "#251314"),
        "builder": lambda *a: shoe_derby(*a, brogue=True),
        "alt": "Oxford brogue kulit burgundy Braga dengan detail perforasi",
    },
    "dago-maryjane": {
        "bg": "#EFDFD8", "halo": "#E4CBC2", "ink": "#4A2E30",
        "leather": ("#793A42", "#4A1E27", "#C39555", "#3C2325", "#251416"),
        "builder": lambda *a: shoe_loafer(*a, mary_jane=True),
        "alt": "Mary Jane kulit maroon Dago dengan strap dan gesper kuningan",
    },
    "cibaduyut-workboot": {
        "bg": "#DFE0D7", "halo": "#CDCFC3", "ink": "#313A31",
        "leather": ("#5B402C", "#332317", "#B4844C", "#4A3826", "#241A12"),
        "builder": lambda *a: shoe_boot(*a, work=True),
        "alt": "Work boot kulit cokelat tua Cibaduyut dengan sol lug",
    },
}


def build_svg(key, cfg):
    leather, leather_dark, accent, sole, sole_dark = cfg["leather"]
    bg, halo, ink = cfg["bg"], cfg["halo"], cfg["ink"]
    shoe = cfg["builder"](leather, leather_dark, accent, sole, sole_dark)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="75 160 750 940" role="img" aria-label="{cfg['alt']}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0.35" y2="1">
      <stop offset="0" stop-color="{bg}"/>
      <stop offset="1" stop-color="{bg}" stop-opacity=".82"/>
    </linearGradient>
    <radialGradient id="halo" cx="50%" cy="42%" r="52%">
      <stop offset="0" stop-color="{halo}"/>
      <stop offset="1" stop-color="{halo}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="leather" x1="0" y1="0" x2="0.7" y2="1">
      <stop offset="0" stop-color="{leather}"/>
      <stop offset=".58" stop-color="{leather}"/>
      <stop offset="1" stop-color="{leather_dark}"/>
    </linearGradient>
    <radialGradient id="shadow" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="{ink}" stop-opacity=".38"/>
      <stop offset=".62" stop-color="{ink}" stop-opacity=".12"/>
      <stop offset="1" stop-color="{ink}" stop-opacity="0"/>
    </radialGradient>
    <filter id="soft"><feGaussianBlur stdDeviation="20"/></filter>
    <filter id="grain">
      <feTurbulence type="fractalNoise" baseFrequency=".82" numOctaves="3" stitchTiles="stitch"/>
      <feColorMatrix type="saturate" values="0"/>
      <feComponentTransfer><feFuncA type="linear" slope=".055"/></feComponentTransfer>
    </filter>
    <filter id="shoeShadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="26" stdDeviation="22" flood-color="{ink}" flood-opacity=".22"/>
    </filter>
  </defs>
  <rect width="900" height="1100" fill="url(#bg)"/>
  <circle cx="450" cy="470" r="330" fill="url(#halo)"/>
  <g fill="none" stroke="{ink}" opacity=".2">
    <circle cx="450" cy="500" r="300" stroke-dasharray="1 10"/>
    <path d="M70 930 H830" stroke-width="1"/>
    <path d="M70 150 H830" stroke-width="1" opacity=".5"/>
  </g>
  <g stroke="{ink}" stroke-width="1.4" opacity=".36">
    <path d="M70 70 h22 M81 59 v22"/><path d="M830 70 h-22 M819 59 v22"/>
    <path d="M70 1030 h22 M81 1019 v22"/><path d="M830 1030 h-22 M819 1019 v22"/>
  </g>
  <g opacity=".5" fill="{ink}" font-family="Georgia, serif" font-size="13" letter-spacing="3">
    <text x="70" y="110">TAPAK</text>
    <text x="830" y="110" text-anchor="end">CIBADUYUT</text>
    <text x="70" y="1000">STUDIO / {key.upper().replace('-', ' ')}</text>
    <text x="830" y="1000" text-anchor="end">BDG — ID</text>
  </g>
  <ellipse cx="466" cy="900" rx="360" ry="62" fill="url(#shadow)" filter="url(#soft)"/>
  <g filter="url(#shoeShadow)">
    {shoe}
  </g>
  <rect width="900" height="1100" filter="url(#grain)" opacity=".9"/>
</svg>
"""


def main():
    for key, cfg in SCENES.items():
        path = OUT / f"{key}.svg"
        path.write_text(build_svg(key, cfg), encoding="utf-8")
        print(f"wrote {path.name}")


if __name__ == "__main__":
    main()
