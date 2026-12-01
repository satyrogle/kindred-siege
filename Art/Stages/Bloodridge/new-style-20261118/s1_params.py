"""Where things are on stage 1 (stage px, 1376 x 768), from `s1_motion.py inspect` and the text maps of 18 Nov."""
# the three sun boats (sails found as red pieces: x 239..306 y 13..65, x 754..789 y 32..55, x 1201..1225 y 49..69)
BOATS = [(168, 4, 404, 100), (700, 20, 848, 84), (1144, 38, 1264, 94)]
BOAT_AMP = [5, 3, 3]                       # px of glide each way over the 8 s loop
BOAT_PH = [0.0, 2.1, 4.2]
# the painted falling stars (heads at 129..133,36..39 and 497..501,80..83, a dim one at the right edge)
STAR_PAINTED = [(122, 22, 152, 44), (492, 68, 516, 88), (1348, 66, 1376, 104)]
# new ones: (start frame, head x, head y); each falls 8 frames, 7 px left and 3 down a frame, clear of boats and sun
STAR_FALLS = [(6, 560, 10), (38, 1340, 12), (70, 150, 60)]
# the eclipse: disc centre and radius from the ring map, the corona out to r 50
ECL_C = (1006, 41)
ECL_R0, ECL_R1 = 21, 50
# flames: the gate's brazier, the brazier by the left obelisk, the one right of the gate, the two near edge braziers,
# the pyramid's fire
FLAMES = [(686, 256, 714, 280), (432, 280, 462, 306), (902, 284, 930, 322), (0, 450, 30, 498), (1342, 440, 1376, 498),
          (980, 110, 1016, 136)]
# ember glows that breathe: (box, period in frames): the doorway, the lintel and its sun, the left obelisk, the two
# gate pylons, the obelisk by the tribute
# (periods divide the 96 frame loop so the join is exact)
EMBERS = [((628, 165, 772, 300), 24), ((620, 88, 772, 186), 32), ((392, 80, 446, 300), 48), ((538, 66, 630, 300), 48),
          ((764, 66, 862, 300), 48), ((1292, 190, 1352, 340), 48)]
# hanging banners: the big one by the left obelisk, the caravan's, the four on the right
BANNERS = [(436, 172, 472, 254), (276, 198, 298, 238), (903, 174, 928, 226), (941, 180, 976, 248),
           (1015, 181, 1046, 238), (1079, 189, 1103, 234)]
BANNER_PH = [0.0, 1.3, 2.2, 3.1, 4.0, 5.0]
