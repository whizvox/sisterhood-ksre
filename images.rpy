init 1 python:
    def sh_image_variants(base_path, base_name, variants, on_find, file_ext="jpg"):
        for variant in variants:
            imgpath = f"{base_path}/{base_name}/{base_name}_{variant}.{file_ext}"
            if renpy.loadable(imgpath):
                on_find(variant, imgpath)
            else:
                renpy.log("[SISTERHOOD] Could not load image: " + imgpath)

    def _sh_sprites(char, variant, image, nude=False):
        renpy.image(f"{char} {variant}", adult(image, use_null=True) if nude else image)
        renpy.image(f"{char} {variant}_ss", adult(sp_sunset(image), use_null=True) if nude else sp_sunset(image))
        renpy.image(f"{char} {variant}_ni", adult(sp_night(image), use_null=True) if nude else sp_night(image))
        renpy.image(f"{char} {variant}_rn", adult(sp_rain(image), use_null=True) if nude else sp_rain(image))

    def sh_sprites(char, faces, poses=None, outfits=None, nude_if=None):
        if poses is None:
            poses = [""]
        if outfits is None:
            outfits = [""]
        for pose in poses:
            for face in faces:
                for outfit in outfits:
                    variant = ""
                    if pose != "":
                        variant += pose + "_"
                    variant += face
                    if outfit != "":
                        variant += "_" + outfit
                    imgpath = f"{sh_path}/sprites/{char}/{char}_{variant}.png"
                    if renpy.loadable(imgpath):
                        _sh_sprites(char, variant, imgpath, nude_if and nude_if(imgpath))
                    closeimgpath = f"{sh_path}/sprites/{char}/close/{char}_{variant}_close.png"
                    if renpy.loadable(closeimgpath):
                        _sh_sprites(char, f"{variant}_close", closeimgpath, nude_if and nude_if(closeimgpath))
                    supercloseimgpath = f"{sh_path}/sprites/{char}/superclose/{char}_{variant}_superclose.png"
                    if renpy.loadable(supercloseimgpath):
                        _sh_sprites(char, f"{variant}_superclose", supercloseimgpath, nude_if and nude_if(supercloseimgpath))

    def phonebox_sprites(char, variants, vanilla=True, xoff=0, yoff=0, cropxoff=0, cropyoff=0, addwidth=0, addheight=0):
        for variant in variants:
            imgpath = f"sprites/{char}/{char}_{variant.replace(' ', '_')}.png"
            if not vanilla:
                imgpath = f"{sh_path}/{imgpath}"
            renpy.image(char + " " + variant + "_phone", Composite(
                (436, 436),
                (0, 0), DynamicDisplayable(_sh_get_phonebox_bg),
                (30 + xoff, 30 + yoff), Crop((20 + cropxoff, 107 + cropyoff, 405 + addwidth, 402 + addheight), char + " " + variant)
            ))

    def sh_bg(base_name):
        return f"{sh_path}/bgs/{base_name}.jpg"

    def sh_bgs(category, locations=None):
        if locations is None:
            renpy.image(f"bg {category}", sh_bg(category))
        else:
            for location in locations:
                renpy.image(f"bg {category}_{location}", sh_bg(category + "_" + location))

    def sh_event(base_name, variants, mark_adult=False):
        sh_image_variants(sh_path + "/event", base_name, variants, lambda variant, path: renpy.image(f"ev {base_name}_{variant}", adult(path) if mark_adult else path))

    def sh_fireflies():
        for i in range(0, 15):
            imgpath = f"{sh_path}/vfx/fireflies/ff{i:02}.png"
            if renpy.loadable(imgpath):
                renpy.image(f"firefly b{i}", imgpath)
            else:
                renpy.log(f"[SISTERHOOD] Could not load firefly image: {imgpath}")
    
    def sh_vfx(vfximg, position=(0, 0), boxstrip=True):
        vfxfile = f"{sh_path}/vfx/{vfximg}.png"
        if boxstrip:
            return Composite(
                (1920, 1080),
                (0, 0), "vfx/boxstrip.png",
                position, vfxfile
            )
        else:
            return vfxfile

    def simple_composite(name, images, size=(1920, 1080), **properties):
        args = []
        args.append(size)
        for img in images:
            args.append((0, 0))
            args.append(img)
        renpy.image(name, Composite(*args, **properties))


    # KS:RE's is_seen function checks for instances of the Trigger class, hence why it's inherited here
    class Special(Trigger):
        def __init__(self, image, trig=None, adult=False):
            self.image = image
            self.trig = image if trig is None else trig
            self.adult = adult

    class GalleryImageSet:
        def __init__(self, thumb, *images, all_adult=False):
            self.thumb = thumb
            self.images = images
            self.all_adult = all_adult

        def get_sfw_images(self):
            if self.all_adult:
                return [img for img in self.images if isinstance(img, Special) and not img.adult]
            else:
                return [img for img in self.images if not isinstance(img, Special) or not img.adult]

    ## returning character sprites
    # overwrite the closeup "boo" sprite since the original is strangely low-quality
    sh_sprites("akira", ["angry", "boo", "cheerful", "depressed", "distant", "peaceful", "pissed", "pleased", "ponder", "sad", "sheepish", "smug", "sweet", "wistful"], poses=["basic"])
    sh_sprites("akira", ["annoyed", "boo", "cheerful", "depressed", "ending", "evil", "kill", "laugh", "lost", "ponder", "resigned", "sad", "sheepish", "smile", "smug", "sweet", "wistful"], poses=["basic"], outfits=["cas"])
    sh_sprites("hanagown", ["blankface_messy", "distant_messy", "remorseful_messy", "plead_messy", "shock_messy", "worry_blush", "worry_messy"])
    sh_sprites("hanako", ["determined", "downangry", "shutsmile"], poses=["emb"])
    sh_sprites("hanako", ["bashful", "distant", "downsmile", "emb", "worry"], poses=["basic", "emb"], outfits=["clip"])
    sh_sprites("hanako", ["blushtimid", "downsmile", "downtimid", "emb", "sad", "smile", "worry", "bashful"], poses=["emb", "basic", "cover"], outfits=["cas_clip", "cas_nohat_clip"])
    sh_sprites("hanako", ["bashful", "distant", "normal", "smile", "worry"], poses=["basic", "cover"], outfits=["sum", "sum_clip"])
    sh_sprites("hanako", ["shock", "speechless", "strain", "worry"], poses=["def", "defarms"], outfits=["sum"])
    sh_sprites("hanako", ["shock", "strain", "uneasy", "worry"], poses=["def", "defarms"], outfits=["sum_clip", "sum_clipunb"])
    sh_sprites("hanako", ["blushing", "blushtimid", "downsad", "downsmile", "downtimid", "emb", "sad", "smile", "timid"], poses=["emb"], outfits=["sum", "sum_clip"])
    sh_sprites("hanako", ["distant"], poses=["basic"], outfits=["cas_nohat"])
    sh_sprites("hanako", ["speechless", "shock", "worry"], poses=["def", "defarms"], outfits=["cas_nohat"])
    sh_sprites("hanako", ["downsadmessy"], poses=["emb"])
    #sh_sprites("hanako", ["downmeek", "downsleep", "meek"], poses=["emb"]) # is this necessary?
    sh_sprites("hanako", ["downmeek", "downsad", "downsmile", "downtimid", "meek", "smile", "timid"], poses=["emb"], outfits=["cas_nohat"])
    sh_sprites("hanako", ["strainmessy", "worrymessy", "determinedmessy", "downdeterminedmessy", "downsadcrymessy", "downsadmessy", "downtimidmessy", "sadmessy", "timidmessy"], poses=["defarms", "emb"])
    sh_sprites("kenji", ["happy", "neutral", "tsun", "worried"], outfits=["gym"])
    sh_sprites("lilly", ["basic_angrycryhands", "basic_concernedhands", "basic_cheerful", "basic_offendedhands", "basic_sad", "basic_satisfied", "cane_cry", "cane_offended_cas", "cane_offended", "cane_sad_cas", "cane_sad", "cane_satisfied_cas", "cane_tearedup"])
    sh_sprites("lilly", ["displeased", "emb", "overjoyed", "veryemb"], poses=["basic", "cane"], outfits=["cas"])
    sh_sprites("lilly", ["cheerful", "concerned", "cry", "displeased", "giggle", "listen", "mad", "oops", "planned", "pout", "offended", "reminisce", "sad", "satisfied", "sleepy", "smile", "smileclosed", "surprised", "weaksmile"], poses=["basic", "cane"], outfits=["sum"])
    sh_sprites("lilly", ["sad"], poses=["back"])
    sh_sprites("lilly", ["behind_smileclosed_nak", "behind_giggle_nak", "behind_concerned_nak"], nude_if=lambda name: True)
    sh_sprites("misha", ["sign_sad_cas", "suspicious", "weaksmile"], poses=["", "perky"])
    sh_sprites("misha", ["weaksmileshort"], poses=["perky"], outfits=["cas"])
    sh_sprites("muto", ["eyebrow"])
    sh_sprites("nomiya", ["laugh"])
    sh_sprites("nurse", ["serious", "sinister"])
    sh_sprites("shizu", ["evil"], poses=["adjust"])
    sh_sprites("shizu", ["sweet"], poses=["behind"], outfits=["cas"])
    sh_sprites("yuukoshang", ["cry_up"])

    ## original character sprites
    sh_sprites("hiroyuki", ["awkward", "bow", "eyebrow", "scold", "serious", "smile", "smileclosed", "speak", "stern", "strained", "thinking", "thinkraised"])
    sh_sprites("hisao", ["annoy", "bashful", "blush", "emb", "frown", "grin", "neutral", "neutralblush", "pout", "shock", "smile", "smileclosed", "speak", "sweet", "worry"], poses=["basic", "cross"], outfits=["uni", "swt", "polo", "bath", "nak"])
    sh_sprites("jun", ["annoyed", "confused", "disturbed", "eyeroll", "happy", "laugh", "pout", "sad", "sadclosed", "serious", "sheepish", "smile", "smileclosed", "smug", "speak", "weaksmile"], poses=["basic", "cast", "raise", "brace", "castraise"])
    sh_sprites("karla", ["angry", "cheerful", "confident", "confused", "displeased", "distant", "laugh", "pissed", "plead", "ponder", "serious", "sheepish", "sheepishclosed", "smile", "smileclosed", "smug", "speak", "troubled", "worried", "wut"], poses=["basic", "cross"], outfits=["", "cas"])
    sh_sprites("miyagi", ["neutral", "resigned", "smile"], poses=["basic", "smoke"])
    sh_sprites("nakamura", ["awkward", "bow", "instruct", "neutral", "smile", "speak", "strain", "thinking"])
    sh_sprites("naomi", ["angry", "annoyed", "concern", "confused", "focus", "grin", "grinclosed", "laugh", "neutral", "seizure", "serious", "sheepish", "shock", "smile", "smileclosed", "wink"], poses=["basic", "bend"])
    sh_sprites("natsume", ["angry", "cheerful", "cry", "determined", "evil", "neutral", "sad", "serious", "smile", "weaksmile"], poses=["basic", "crutch", "hands"])
    sh_sprites("takawa", ["calculating", "devious", "happy", "serious", "smile", "stern", "sweet", "weaksmile", "worried"])

    phonebox_sprites("akira", ["basic_smile", "basic_smug", "basic_sweet", "basic_annoyed", "basic_resigned", "basic_laugh", "basic_lost", "basic_boo", "basic_cheerful", "basic_lost", "basic_angry"])
    phonebox_sprites("hanagown", ["worry", "distant", "irritated", "normal"])
    phonebox_sprites("hanako", ["basic_worry", "def_worry"], xoff=-45)
    phonebox_sprites("hanako", ["emb_smile", "emb_timid", "emb_blushing"])
    phonebox_sprites("hiroyuki", ["speak", "serious", "thinking", "awkward", "scold", "smileclosed", "smile"], xoff=-22, cropxoff=130, cropyoff=-110, addwidth=14)
    phonebox_sprites("hisao", ["basic_grin_swt", "basic_neutral_polo", "basic_neutral_swt", "basic_neutral_uni", "basic_smile_swt", "basic_smile_uni", "basic_speak_polo", "basic_speak_uni", "basic_sweet_polo", "basic_worry_polo", "basic_sweet_swt"], cropxoff=95, cropyoff=-90)
    phonebox_sprites("karla", ["basic_smile_cas", "basic_sheepish_cas", "basic_ponder_cas", "basic_distant_cas", "basic_troubled_cas", "basic_displeased_cas", "basic_smileclosed_cas", "basic_cheerful_cas"], vanilla=False, xoff=20, cropxoff=150, cropyoff=-100)
    phonebox_sprites("lilly", ["basic_cheerful_sum", "basic_concerned", "basic_concerned_sum" "basic_displeased", "basic_displeased_sum", "cane_oops", "basic_reminisce", "basic_reminisce_sum", "basic_sad", "basic_sad_sum", "basic_sleepy_sum", "basic_smile_sum", "basic_smileclosed", "basic_smileclosed_sum", "basic_weaksmile", "basic_weaksmile_sum", "cane_giggle_sum", "cane_oops_sum", "cane_satisfied", "cane_satisfied_sum", "cane_sleepy"], cropyoff=-40)
    phonebox_sprites("naomi", ["basic_angry", "basic_annoyed", "basic_concern", "basic_serious"], xoff=-20, cropyoff=-45)

    sh_event("wheatfield", ["smile", "talk", "dreamy", "awkward"])
    sh_event("funindark", ["hug_rest", "hug_rest_large", "hug_neck", "hug_cheek", "hug_kiss", "hug_look", "hug_awkward"])
    sh_event("funindark", ["naked_touch", "naked_touch_close", "naked_hand", "naked_hand_close", "naked_breast", "naked_breast_large", "naked_grab", "naked_grab_close", "naked_masturbate", "naked_climax", "naked_climax_close"], mark_adult=True)
    sh_event("hotel", ["onhanako", "onhanako_large"])
    sh_event("hotel", ["onhisao", "onhisao_large", "mirror", "layontop", "thigh", "thigh_large", "thigh_climax", "masturbate", "masturbate_climax", "bed", "bed_climax"], mark_adult=True)
    sh_event("ballroomdance", ["emb_large", "emb_normal", "smile_large", "smile_normal"])
    sh_event("rooftopkiss", ["normal"])
    sh_event("caress", ["normal", "large"])
    sh_event("planeride", ["bliss", "bliss_large", "pout", "blanket", "listen", "frown", "weaksmile"])
    sh_event("celloandwine", ["cello_play", "cello_lookup", "block_pout", "block_grin", "lap_tease", "lap_rest", "lap_cover", "lap_feel", "lap_clap", "lap_victory", "lap_kiss"])
    sh_event("pillowtalk", ["blanket", "caress", "comfort", "kiss"])
    sh_event("soapopera", ["hisao1_back", "hisao1_back_large", "hisao1_lay", "hisao1_lay_large", "hanako1_back", "hanako1_back_large", "hanako1_hair_large", "hisao2_hug", "hisao2_hug_large", "hisao2_erection", "hisao2_erection_large", "hisao2_handy_large", "hisao2_climax_large", "hanako2_caress_large", "hanako2_spray_large", "hanako2_climax"], mark_adult=True)
    sh_event("eveningsnack", ["cuddle"])
    sh_event("eveningsnack", ["cuddle_naked", "hipamper", "hiplay", "bj1_look", "bj1_lick", "bj1_pleasure", "bj1_awkward", "bj2_pleasure", "bj2_climax", "hapamper", "haplay", "cun1_look", "cun1_tounge", "cun1_push", "cun2_pleasure", "cun2_eatout", "cun2_climax"], mark_adult=True)
    sh_event("tipsyfun", ["stand_close", "collapse_morning", "collapse_morningclosed", "collapse_morningclosed_blur"])
    sh_event("tipsyfun", ["stand_naked", "doggystyle", "doggystyle_closed", "collapse_climax", "collapse_climaxclosed"], mark_adult=True)
    sh_event("withoutthinking", ["lilly", "lilly_crowd", "cpr", "cpr_nohisao", "cpr_nohisao_large", "cpr_cover", "cpr_cover_large", "cpr_paramedics"])
    sh_event("bedridden", ["lillyakira", "akira", "akhiha"])
    sh_event("sharedsoak", ["hisao_relax", "hisao_talk", "lilly_relax", "lilly_shoulder", "lilly_recoil", "lilly_hug_large", "lilly_reciprocate", "lilly_lean", "lilly_support"]),
    sh_event("hanakohistory", ["bed", "bed_pain", "fire", "fire_alone", "urn", "read", "read_leave", "read_alone", "play", "play_tease", "bully", "bully_cry", "gate"])
    sh_event("akirapast", ["argument", "elemschool", "grandparents1", "grandparents2", "midschool", "promotion", "study1", "study2", "unfavorite", "vacation"])
    sh_event("bedside", ["headsets", "papers", "sit", "soup", "wine"])
    sh_event("sadspooning", ["tearoom"])

    sh_fireflies()

    sh_bgs("inverness", ["shore", "street", "pubdoor", "pubback", "pubbilliards", "field", "culloden", "tree"])
    sh_bgs("satou", ["patio", "entrance", "entrance_blur", "grounds", "livingroom", "livingroom_ni", "masterbed_ni", "stairs", "stairs_blur", "guestroom", "kitchen", "kitchen_ni", "bathroom", "bathroom_ni", "bathroom_blur_ni", "study", "study_blur", "changingroom", "guestroom_blur", "guestroom_ni", "guest2"])
    sh_bgs("school", ["dormcommon", "dormhanako_empty", "dormkitchen", "dormnaomi", "examboard", "firstaidclass", "gymext", "gymint_exam", "hallway4", "newspaper", "office", "staircase3", "teacherlounge", "therapist", "therapist_blur1", "therapist_blur2"])
    sh_bgs("hok", ["field_ni", "houseext_ni", "bedroom", "newspaper"])
    sh_bgs("arcade", ["airhockey", "fightgame", "shooter", "floor", "crane", "bike"])
    sh_bgs("city", ["coffeeshop", "karokebooth"])
    sh_bgs("hotel", ["bathroom", "room"])
    sh_bgs("fanres", ["entrance", "table"])
    sh_bgs("hosp", ["ceiling_blur", "hallway", "office", "room2_blur"])
    sh_bgs("airport", ["coffeeshop", "baggageclaim", "inverness"])
    sh_bgs("plane", ["cabin", "seat", "window_runway", "window_city", "window_clouds", "bathroom"])
    sh_bgs("raigmore", ["ambulance", "ambulance_blur", "elevator", "entrance", "hallway", "office", "room", "waitroom", "waitcard"])
    sh_bgs("smt", ["reception", "office"])
    sh_bgs("misc", ["akira_car", "car_ss", "hiroyukicar", "hiroyukicar_ni"])
    sh_bgs("hisao", ["livingroom", "kitchen", "bedroom"])
    sh_bgs("satoujp", ["dining", "entryway", "ext", "guest", "kitchen_ni", "livingroom", "stairs", "station"])
    sh_bgs("yuichi", ["intercom", "genkan", "dining"])
    sh_bgs("kasshoku", ["entrance", "entrance_ni", "grounds", "journalentry", "journalhall", "classroom", "bleachers", "lecturehall", "englishcafe", "grounds2_ni", "restroom"])
    sh_bgs("suburb", ["park_ni"])
    sh_bgs("shrine", ["entrance", "ext", "ext_ni", "int", "tree_ni"])

    # memory-specific event CGs
    simple_composite("evg pillowtalk_2", ["ev pillowtalk_comfort", "pillowtalkhisao upsmile"])
    simple_composite("evg pillowtalk_3", ["ev pillowtalk_comfort", "pillowtalkhisao concern", "pillowtalkhanako up"])
    simple_composite("evg pillowtalk_4", ["ev pillowtalk_comfort", "pillowtalkhisao grin", "pillowtalkhanako grin"])
    simple_composite("evg pillowtalk_5", ["ev pillowtalk_blanket", "pillowtalkhanako smileblush"])

init 1:
    # gallery images
    define sh_gallery_images = [
        GalleryImageSet("wheatfield", "ev wheatfield_smile", "ev wheatfield_awkward", "ev wheatfield_dreamy", "ev wheatfield_talk"),
        GalleryImageSet("funindark", "ev funindark_hug_rest", "ev funindark_hug_neck", "ev funindark_hug_cheek", "ev funindark_hug_kiss", "ev funindark_hug_look", "ev funindark_hug_awkward"),
        GalleryImageSet("funindark_h", Trigger("ev funindark_naked_touch_close", "ev funindark_naked_touch"), Trigger("ev funindark_naked_hand_close", "ev funindark_naked_hand"), Trigger("ev funindark_naked_breast_large", "ev funindark_naked_breast"), "ev funindark_naked_grab", "ev funindark_naked_masturbate", "ev funindark_naked_climax", all_adult=True),
        GalleryImageSet("hotel", Special("ev hotel_onhanako", trig="ev hotel_onhanako_large"), "ev hotel_onhisao", "ev hotel_mirror", "ev hotel_layontop", "ev hotel_thigh", "ev hotel_thigh_climax", "ev hotel_masturbate", "ev hotel_masturbate_climax", "ev hotel_bed", "ev hotel_bed_climax", all_adult=True),
        GalleryImageSet("pillowtalk", "ev pillowtalk_comfort dark", Trigger("ev pillowtalk_comfort dark", "evg pillowtalk dark g2"), Trigger("ev pillowtalk_comfort dark", "evg pillowtalk dark g3"), Trigger("ev pillowtalk_comfort dark", "evg pillowtalk dark g4"), "ev pillowtalk_kiss", Trigger("ev pillowtalk_comfort", "evg pillowtalk_2"), Trigger("ev pillowtalk_comfort", "evg pillowtalk_3"), Trigger("ev pillowtalk_comfort", "evg pillowtalk_4"), "ev pillowtalk_blanket", Trigger("ev pillowtalk_blanket", "evg pillowtalk_5"), "ev pillowtalk_caress", "ev pillowtalk_blanket dark", Trigger("ev pillowtalk_blanket dark", "evg pillowtalk dark2"), Trigger("ev pillowtalk_blanket dark", "evg pillowtalk dark3"), Trigger("ev pillowtalk_blanket dark", "evg pillowtalk dark4")),
        GalleryImageSet("ballroomdance", Trigger("ev ballroomdance_emb_large", "ev ballroomdance_emb_normal"), Trigger("ev ballroomdance_smile_large", "ev ballroomdance_smile_normal")),
        GalleryImageSet("rainyroad", "ev rainyroad"),
        GalleryImageSet("rooftopkiss", "ev rooftopkiss_normal"),
        GalleryImageSet("caress", "ev caress_normal"),
        GalleryImageSet("planeride", "ev planeride_bliss", "ev planeride_pout", "ev planeride_blanket", "ev planeride_listen", "ev planeride_frown", "ev planeride_weaksmile"),
        GalleryImageSet("celloandwine_1", "ev celloandwine_cello_play", "ev celloandwine_cello_lookup"),
        GalleryImageSet("celloandwine_2", "ev celloandwine_block_pout", "ev celloandwine_block_grin", "ev celloandwine_lap_tease", "ev celloandwine_lap_rest", "ev celloandwine_lap_cover", "ev celloandwine_lap_feel", "ev celloandwine_lap_clap", "ev celloandwine_lap_victory", "ev celloandwine_lap_kiss"),
        GalleryImageSet("tipsyfun", Special("ev tipsyfun_stand_close"), "ev tipsyfun_stand_naked", "ev tipsyfun_doggystyle", "ev tipsyfun_doggystyle_closed", "ev tipsyfun_collapse_climax", "ev tipsyfun_collapse_climaxclosed", Special("ev tipsyfun_collapse_morningclosed"), Special("ev tipsyfun_collapse_morning"), all_adult=True),
        GalleryImageSet("soapopera", "ev soapopera_hisao1_back", "ev soapopera_hisao1_lay", "ev soapopera_hanako1_back", "ev soapopera_hanako1_hair_large", Trigger("ev soapopera_hanako1_hair_large", "evg soapopera_hanako1_hairtalk"), "ev soapopera_hisao2_hug", Trigger("ev soapopera_hisao2_erection_large", "ev soapopera_hisao2_erection"), "ev soapopera_hisao2_handy_large", "ev soapopera_hisao2_climax_large", "ev soapopera_hanako2_caress_large", "ev soapopera_hanako2_spray_large", "ev soapopera_hanako2_climax", all_adult=True),
        GalleryImageSet("sharedsoak_hisao", Trigger("ev sharedsoak_hisao_talk", "evg sharedsoak_hisao_talk1"), "ev sharedsoak_hisao_talk", Trigger("ev sharedsoak_hisao_talk", "evg sharedsoak_hisao_talk3"), "ev sharedsoak_hisao_relax"),
        GalleryImageSet("eveningsnack", Special("ev eveningsnack_cuddle"), "ev eveningsnack_cuddle_naked", "ev eveningsnack_hipamper", "ev eveningsnack_hiplay", "ev eveningsnack_bj1_look", "ev eveningsnack_bj1_lick", "ev eveningsnack_bj1_pleasure", "ev eveningsnack_bj1_awkward", "ev eveningsnack_bj2_pleasure", "ev eveningsnack_bj2_climax", "ev eveningsnack_hapamper", "ev eveningsnack_haplay", "ev eveningsnack_cun1_look", "ev eveningsnack_cun1_tounge", "ev eveningsnack_cun1_push", "ev eveningsnack_cun2_pleasure", "ev eveningsnack_cun2_eatout", "ev eveningsnack_cun2_climax", all_adult=True),
        GalleryImageSet("withoutthinking", "ev withoutthinking_lilly", "ev withoutthinking_lilly_crowd", "ev withoutthinking_cpr", "ev withoutthinking_cpr_nohisao", "ev withoutthinking_cpr_cover_large", "ev withoutthinking_cpr_paramedics"),
        GalleryImageSet("bedridden", "ev bedridden_lillyakira", Trigger("ev bedridden_lillyakira", "evg bedridden_lillyakira_2"), Trigger("ev bedridden_lillyakira", "evg bedridden_lillyakira_3"), Trigger("ev bedridden_lillyakira", "evg bedridden_lillyakira_4"), "ev bedridden_akira", Trigger("ev bedridden_akira", "evg bedridden_akira_2"), Trigger("ev bedridden_akira", "evg bedridden_akira_3"), Trigger("ev bedridden_akira", "evg bedridden_akira_4"), "ev bedridden_akhiha", Trigger("ev bedridden_akhiha", "evg bedridden_akhiha_2"), Trigger("ev bedridden_akhiha", "evg bedridden_akhiha_3"), Trigger("ev bedridden_akhiha", "evg bedridden_akhiha_4"), Trigger("ev bedridden_akhiha", "evg bedridden_akhiha_5"), Trigger("ev bedridden_akhiha", "evg bedridden_akhiha_6"), Trigger("ev bedridden_akhiha", "evg bedridden_akhiha_7"), Trigger("ev bedridden_akhiha", "evg bedridden_akhiha_8"), Trigger("ev bedridden_akhiha", "evg bedridden_akhiha_9")),
        GalleryImageSet("akirapast", "ev akirapast_vacation", "ev akirapast_unfavorite", "ev akirapast_elemschool", "ev akirapast_midschool", "ev akirapast_argument", "ev akirapast_promotion", "ev akirapast_grandparents1", "ev akirapast_grandparents2", "ev akirapast_study1", "ev akirapast_study2"),
        GalleryImageSet("sharedsoak_lilly", "ev sharedsoak_lilly_relax", Trigger("sharedsoaklilly smile", "evg sharedsoak_lilly_2"), Trigger("sharedsoaklilly grimace", "evg sharedsoak_lilly_3"), Trigger("sharedsoaklilly talkneutral", "evg sharedsoak_lilly_4"), Trigger("sharedsoaklilly talksheepish", "evg sharedsoak_lilly_5"), Trigger("sharedsoaklilly smile", "evg sharedsoak_lilly_6"), Trigger("sharedsoakhanako2 talk", "evg sharedsoak_lilly_7"),"ev sharedsoak_lilly_shoulder", Trigger("sharedsoakhanako2 shoulder", "evg sharedsoak_lilly_8"), "ev sharedsoak_lilly_recoil", Trigger("sharedsoakhanako2 talksad", "evg sharedsoak_lilly_9"), Trigger("sharedsoakhanako2 cry", "evg sharedsoak_lilly_10"), Trigger("sharedsoakhanako2 sniffle", "evg sharedsoak_lilly_11"), "ev sharedsoak_lilly_hug_large", "ev sharedsoak_lilly_reciprocate", "ev sharedsoak_lilly_lean", "ev sharedsoak_lilly_support"),
        GalleryImageSet("hanakohistory", "ev hanakohistory_bed", "ev hanakohistory_bed_pain", "ev hanakohistory_fire", "ev hanakohistory_fire_alone", "ev hanakohistory_urn", "ev hanakohistory_read", "ev hanakohistory_read_leave", "ev hanakohistory_read_alone", "ev hanakohistory_play", "ev hanakohistory_play_tease", "ev hanakohistory_bully", "ev hanakohistory_bully_cry", "ev hanakohistory_gate"),
    ]
    define sh_sfw_gallery_images = []
    python:
        for imgs in sh_gallery_images:
            images = imgs.get_sfw_images()
            if len(images) > 0:
                sh_sfw_gallery_images.append(GalleryImageSet(imgs.thumb, *images))

    # special sprites
    image takawa serious_close_blur1 = f"{sh_path}/sprites/takawa/close/takawa_serious_close_blur1.png"
    image takawa serious_close_blur2 = f"{sh_path}/sprites/takawa/close/takawa_serious_close_blur2.png"
    image takawa smile_close_blur1 = f"{sh_path}/sprites/takawa/close/takawa_smile_close_blur1.png"
    image takawa smile_close_blur2 = f"{sh_path}/sprites/takawa/close/takawa_smile_close_blur2.png"
    image naomi bend_laugh_superclose = f"{sh_path}/sprites/naomi/superclose/naomi_bend_laugh_superclose.png"

    # backgrounds
    image bg school_road_run_rn = rain(sh_bg("school_road_run"))
    image bg suburb_roadcenter_run_rn = rain(sh_bg("suburb_roadcenter_run"))
    image bg satou_entrance_blur_ss = sunset(sh_bg("satou_entrance_blur"))
    image bg raigmore_entrance_ss = sunset(sh_bg("raigmore_entrance"))
    image bg city_coffeeshop_ss = sunset(sh_bg("city_coffeeshop"))
    image bg kasshoku_grounds_ss = sunset(sh_bg("kasshoku_grounds"))
    image bg kasshoku_entrance_ss = sunset(sh_bg("kasshoku_entrance"))

    # special events
    image ev pillowtalk_blanket dark = f"{sh_path}/event/pillowtalk/pillowtalk_blanket_dark.jpg"
    image ev pillowtalk_comfort dark = f"{sh_path}/event/pillowtalk/pillowtalk_comfort_dark.jpg"
    image pillowtalkhanako down dark = f"{sh_path}/event/pillowtalk/pillowtalk_hanako_down_dark.png"
    image pillowtalkhanako grin = f"{sh_path}/event/pillowtalk/pillowtalk_hanako_grin.png"
    image pillowtalkhanako grin dark = f"{sh_path}/event/pillowtalk/pillowtalk_hanako_grin_dark.png"
    image pillowtalkhanako grinblush dark = f"{sh_path}/event/pillowtalk/pillowtalk_hanako_grinblush_dark.png"
    image pillowtalkhanako smileblush = f"{sh_path}/event/pillowtalk/pillowtalk_hanako_smileblush.png"
    image pillowtalkhanako smileblush dark = f"{sh_path}/event/pillowtalk/pillowtalk_hanako_smileblush_dark.png"
    image pillowtalkhanako smileupblush dark = f"{sh_path}/event/pillowtalk/pillowtalk_hanako_smileupblush_dark.png"
    image pillowtalkhanako up = f"{sh_path}/event/pillowtalk/pillowtalk_hanako_up.png"
    image pillowtalkhanako up dark = f"{sh_path}/event/pillowtalk/pillowtalk_hanako_up_dark.png"
    image pillowtalkhanako upblush dark = f"{sh_path}/event/pillowtalk/pillowtalk_hanako_upblush_dark.png"
    image pillowtalkhisao concern = f"{sh_path}/event/pillowtalk/pillowtalk_hisao_concern.png"
    image pillowtalkhisao concern dark = f"{sh_path}/event/pillowtalk/pillowtalk_hisao_concern_dark.png"
    image pillowtalkhisao grin = f"{sh_path}/event/pillowtalk/pillowtalk_hisao_grin.png"
    image pillowtalkhisao grin dark = f"{sh_path}/event/pillowtalk/pillowtalk_hisao_grin_dark.png"
    image pillowtalkhisao smile dark = f"{sh_path}/event/pillowtalk/pillowtalk_hisao_smile_dark.png"
    image pillowtalkhisao talk dark = f"{sh_path}/event/pillowtalk/pillowtalk_hisao_talk_dark.png"
    image pillowtalkhisao upsmile = f"{sh_path}/event/pillowtalk/pillowtalk_hisao_upsmile.png"
    image pillowtalkhisao upsmile dark = f"{sh_path}/event/pillowtalk/pillowtalk_hisao_upsmile_dark.png"
    image ev pillowtalk dark2 = f"{sh_path}/event/pillowtalk/pillowtalk_dark2.png"
    image pillowtalkhanako up dark2 = f"{sh_path}/event/pillowtalk/pillowtalk_hanako_up_dark2.png"
    image pillowtalkhanako down dark2 = f"{sh_path}/event/pillowtalk/pillowtalk_hanako_down_dark2.png"

    image ev rainyroad:
        block:
            rain(f"{sh_path}/event/rainyroad/rainyroad_a.jpg") with Dissolve(0.5)
            0.5
            rain(f"{sh_path}/event/rainyroad/rainyroad_b.jpg") with Dissolve(0.5)
            0.5
            repeat
    image rainmemory = Composite(
        (1920, 1080),
        (0, 0), "bg suburb_roadcenter_rn",
        (0, 0), "rain normal"
    )

    image soapopera_hanako talk = f"{sh_path}/event/soapopera/soapopera_hanako1_hairtalk_hanako.png"
    image soapopera_hisao talk = f"{sh_path}/event/soapopera/soapopera_hanako1_hairtalk_hisao.png"
    image soapopera_hisao climax = f"{sh_path}/event/soapopera/soapopera_hisao2_climax_hisao.png"

    image sharedsoakhisao talk = f"{sh_path}/event/sharedsoak/sharedsoak_hisao_hisaotalk.png"
    image sharedsoakhisao smile = f"{sh_path}/event/sharedsoak/sharedsoak_hisao_hisaosmile.png"
    image sharedsoakhanako smile = f"{sh_path}/event/sharedsoak/sharedsoak_hisao_hanakosmile.png"
    image sharedsoakhanako frown = f"{sh_path}/event/sharedsoak/sharedsoak_hisao_hanakofrown.png"

    image bedridden_lilly smile = f"{sh_path}/event/bedridden/bedridden_lilly_smile_overlay.png"
    image bedridden_lilly listen = f"{sh_path}/event/bedridden/bedridden_lilly_listen_overlay.png"
    image bedridden_lilly angry = f"{sh_path}/event/bedridden/bedridden_lilly_angry_overlay.png"
    image bedridden_akira frown = f"{sh_path}/event/bedridden/bedridden_akira_frown_overlay.png"
    image bedridden_akira glare = f"{sh_path}/event/bedridden/bedridden_akira_glare_overlay.png"
    image bedridden_akira shout = f"{sh_path}/event/bedridden/bedridden_akira_shout_overlay.png"
    image bedridden_akira stun = f"{sh_path}/event/bedridden/bedridden_akira_stun_overlay.png"
    image bedridden_akira distant = f"{sh_path}/event/bedridden/bedridden_akira_distant_overlay.png"
    image bedridden_hiroyuki angry = f"{sh_path}/event/bedridden/bedridden_hiroyuki_angry_overlay.png"
    image bedridden_hiroyuki angry_large = f"{sh_path}/event/bedridden/bedridden_hiroyuki_angry_overlay_large.png"
    image bedridden_hiroyuki concern_large = f"{sh_path}/event/bedridden/bedridden_hiroyuki_concern_overlay_large.png"
    image bedridden_hiroyuki content_large = f"{sh_path}/event/bedridden/bedridden_hiroyuki_content_overlay_large.png"
    image bedridden_hiroyuki discomfort = f"{sh_path}/event/bedridden/bedridden_hiroyuki_discomfort_overlay.png"
    image bedridden_hiroyuki discomfort_large = f"{sh_path}/event/bedridden/bedridden_hiroyuki_discomfort_overlay_large.png"
    image bedridden_hiroyuki relieved_large = f"{sh_path}/event/bedridden/bedridden_hiroyuki_relieved_overlay_large.png"
    image bedridden_hiroyuki shout = f"{sh_path}/event/bedridden/bedridden_hiroyuki_shout_overlay.png"
    image bedridden_hiroyuki smile_large = f"{sh_path}/event/bedridden/bedridden_hiroyuki_smile_overlay_large.png"
    image bedridden_hiroyuki listen_large = f"{sh_path}/event/bedridden/bedridden_hiroyuki_listen_overlay_large.png"
    image bedridden_hanako downsmile = f"{sh_path}/event/bedridden/bedridden_hanako_downsmile_overlay_large.png"
    image bedridden_hanako concern = f"{sh_path}/event/bedridden/bedridden_hanako_concern_overlay_large.png"
    image bedridden_hanako downconcern = f"{sh_path}/event/bedridden/bedridden_hanako_downconcern_overlay_large.png"
    image bedridden_hanako unsure = f"{sh_path}/event/bedridden/bedridden_hanako_unsure_overlay_large.png"
    image bedridden_hanako sad = f"{sh_path}/event/bedridden/bedridden_hanako_sad_overlay_large.png"
    image bedridden_hanako downsad = f"{sh_path}/event/bedridden/bedridden_hanako_downsad_overlay_large.png"

    # gallery-specific event CGs
    image evg pillowtalk dark g2 = Composite(
        (1920, 1080),
        (0, 0), "ev pillowtalk_comfort dark",
        (0, 0), "pillowtalkhanako down dark",
        (0, 0), "pillowtalkhisao concern dark"
    )
    image evg pillowtalk dark g3 = Composite(
        (1920, 1080),
        (0, 0), "ev pillowtalk_comfort dark",
        (0, 0), "pillowtalkhanako up dark",
        (0, 0), "pillowtalkhisao talk dark"
    )
    image evg pillowtalk dark g4 = Composite(
        (1920, 1080),
        (0, 0), "ev pillowtalk_comfort dark",
        (0, 0), "pillowtalkhanako grin dark",
        (0, 0), "pillowtalkhisao grin dark"
    )
    image evg soapopera_hanako1_hairtalk = Composite(
        (1920, 1080),
        (0, 0), Transform("ev soapopera_hanako1_hair_large", zoom=0.5),
        (0, 0), Transform("soapopera_hanako talk", zoom=0.5),
        (0, 0), Transform("soapopera_hisao talk", zoom=0.5)
    )
    image evg sharedsoak_hisao_talk1 = Composite(
        (1920, 1080),
        (0, 0), "ev sharedsoak_hisao_talk",
        (0, 0), "sharedsoakhisao smile",
        (0, 0), "sharedsoakhanako smile"
    )
    image evg sharedsoak_hisao_talk3 = Composite(
        (1920, 1080),
        (0, 0), "ev sharedsoak_hisao_talk",
        (0, 0), "sharedsoakhisao talk",
        (0, 0), "sharedsoakhanako frown"
    )
    image evg bedridden_lillyakira_2 = Composite(
        (1920, 1080),
        (0, 0), "ev bedridden_lillyakira",
        (0, 0), "bedridden_akira glare",
        (0, 0), "bedridden_lilly smile",
        (0, 0), "bedridden_hiroyuki discomfort"
    )
    image evg bedridden_lillyakira_3 = Composite(
        (1920, 1080),
        (0, 0), "ev bedridden_lillyakira",
        (0, 0), "bedridden_akira shout",
        (0, 0), "bedridden_lilly listen",
        (0, 0), "bedridden_hiroyuki angry"
    )
    image evg bedridden_lillyakira_4 = Composite(
        (1920, 1080),
        (0, 0), "ev bedridden_lillyakira",
        (0, 0), "bedridden_akira glare",
        (0, 0), "bedridden_lilly angry",
        (0, 0), "bedridden_hiroyuki discomfort"
    )
    image evg bedridden_akira_2 = Composite(
        (1920, 1080),
        (0, 0), "ev bedridden_akira",
        (0, 0), "bedridden_akira frown",
        (0, 0), "bedridden_hiroyuki angry"
    )
    image evg bedridden_akira_3 = Composite(
        (1920, 1080),
        (0, 0), "ev bedridden_akira",
        (0, 0), "bedridden_akira stun",
        (0, 0), "bedridden_hiroyuki shout"
    )
    image evg bedridden_akira_4 = Composite(
        (1920, 1080),
        (0, 0), "ev bedridden_akira",
        (0, 0), "bedridden_akira distant",
        (0, 0), "bedridden_hiroyuki angry"
    )
    image evg bedridden_akhiha_2 = Composite(
        (1920, 1080),
        (0, 0), Transform("ev bedridden_akhiha", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hanako downsad", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hiroyuki discomfort_large", crop=(1448, 158, 2083, 1171))
    )
    image evg bedridden_akhiha_3 = Composite(
        (1920, 1080),
        (0, 0), Transform("ev bedridden_akhiha", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hanako concern", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hiroyuki concern_large", crop=(1448, 158, 2083, 1171))
    )
    image evg bedridden_akhiha_4 = Composite(
        (1920, 1080),
        (0, 0), Transform("ev bedridden_akhiha", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hanako unsure", crop=(1448, 158, 2083, 1171)),
    )
    image evg bedridden_akhiha_5 = Composite(
        (1920, 1080),
        (0, 0), Transform("ev bedridden_akhiha", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hanako downconcern", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hiroyuki discomfort_large", crop=(1448, 158, 2083, 1171))
    )
    image evg bedridden_akhiha_6 = Composite(
        (1920, 1080),
        (0, 0), Transform("ev bedridden_akhiha", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hanako sad", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hiroyuki listen_large", crop=(1448, 158, 2083, 1171))
    )
    image evg bedridden_akhiha_7 = Composite(
        (1920, 1080),
        (0, 0), Transform("ev bedridden_akhiha", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hanako sad", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hiroyuki smile_large", crop=(1448, 158, 2083, 1171))
    )
    image evg bedridden_akhiha_8 = Composite(
        (1920, 1080),
        (0, 0), Transform("ev bedridden_akhiha", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hanako downsmile", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hiroyuki relieved_large", crop=(1448, 158, 2083, 1171))
    )
    image evg bedridden_akhiha_9 = Composite(
        (1920, 1080),
        (0, 0), Transform("ev bedridden_akhiha", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hanako downconcern", crop=(1448, 158, 2083, 1171)),
        (0, 0), Transform("bedridden_hiroyuki content_large", crop=(1448, 158, 2083, 1171))
    )

    image shrdraw_heart = Text(_("{size=133}{font=symbols}♡"))
    image shrdraw_plus1 = Text(_("{size=133}{font=symbols}♡{/font} + 1"))
    image shrdraw_plus2 = Text(_("{size=133}{font=symbols}♡{/font} + 2"))
    image shrdraw_times10 = Text(_("{size=133}{font=symbols}♡{/font} x 10"))
    image shrdraw_times100 = Text(_("{size=133}{font=symbols}♡{/font} x 100"))
    image shrdraw_mathismypassion = Text(_("{size=133}{font=symbols}π²{/font}! x {font=symbols}♡"))
    image shrdraw_cutiepie = Text(_("{size=133}CUTIEPIE"))
    image shrdraw_honeybun = Text(_("{size=133}HONEYBUN"))
    image shrdraw_sunshine = Text(_("{size=133}SUNSHINE"))
    image shrdraw_cupcake = Text(_("{size=133}CUPCAKE"))
    image shrdraw_cuddlebug = Text(_("{size=133}CUDDLEBUG"))
    image shrdraw_sweetheart = Text(_("{size=133}SWEETHEART"))
    image shrdraw_sweetheart_big = Text(_("{size=160}SWEETHEART!!!"))
    image shrdraw_buttercup = Text(_("{size=133}BUTTERCUP"))
    image shrdraw_dumpling = Text(_("{size=133}DUMPLING"))
    image shrdraw_songbird = Text(_("{size=133}SONGBIRD"))
    image shrdraw_snugglywuggle = Text(_("{size=133}SNUGGLYWUGGLE"))
    image shrdraw_beautiful = Text(_("{size=133}BEAUTIFUL"))

    # vfx
    image go_board = f"{sh_path}/vfx/go_board.png"
    image hisao_roof_blur1 = f"{sh_path}/vfx/hisao_roof_blur1.jpg"
    image hisao_roof_blur2 = f"{sh_path}/vfx/hisao_roof_blur2.jpg"
    image bouquet = f"{sh_path}/vfx/bouquet.png"
    image hanako_dormhisao_blur = f"{sh_path}/vfx/hanako_dormhisao_blur.jpg"
    image hanako_hairclip = f"{sh_path}/vfx/hanako_hairclip.png"
    image niji_plush = f"{sh_path}/vfx/niji_plush.png"
    image hanako_camera = f"{sh_path}/vfx/hanako_camera.png"
    image darkness:
        block:
            f"{sh_path}/vfx/darkness/darkness_1.jpg" with dissolve
            0.5
            f"{sh_path}/vfx/darkness/darkness_2.jpg" with dissolve
            0.5
            repeat
    image winebottles = Composite(
        (1920, 1080),
        (0, 0), "vfx/boxstrip.png",
        (0, 0), f"{sh_path}/vfx/winebottles.png"
    )
    image tandembike empty = f"{sh_path}/vfx/tandembike/empty.png"
    image tandembike hanako shock = f"{sh_path}/vfx/tandembike/hanako.png"
    image tandembike hanako worry = Composite(
        (1515, 934),
        (0, 0), f"{sh_path}/vfx/tandembike/hanako.png",
        (0, 0), f"{sh_path}/vfx/tandembike/hanako_worry.png"
    )
    image tandembike karlalilly = f"{sh_path}/vfx/tandembike/karlalilly.png"
    image tandembikekarla speak = f"{sh_path}/vfx/tandembike/karla_speak.png"
    image tandembikelilly smileclosed = f"{sh_path}/vfx/tandembike/lilly_smileclosed.png"
    image drizzle = Composite(
        (1920, 1080),
        (0, 0), sh_drizzle(),
        (0, 0), sh_drizzle(0.1, -1.2, 1.2)
    )
    image newclassphoto = sh_vfx("newclassphoto")
    image teddybear = sh_vfx("teddybear")
    image carseats = sh_vfx("carseats", boxstrip=False)
    image hankerchief = sh_vfx("hankerchief")
    image aedunit = sh_vfx("aed")
    image adoptionpapers1 = sh_vfx("adoptionpapers1", boxstrip=False)
    image flower_arrangement_1 = sh_vfx("flower_arrangement_1", boxstrip=False)
    image flower_arrangement_2 = sh_vfx("flower_arrangement_2", boxstrip=False)
    image flower_arrangement_3 = sh_vfx("flower_arrangement_3", boxstrip=False)


    # logos
    image shlogo quill = f"{sh_path}/logo/logo_quill.png"
    image shlogo title = f"{sh_path}/logo/logo_title.png"
    image shlogo quill_outline = f"{sh_path}/logo/logo_quill_outline.png"
    image shlogo title_outline = f"{sh_path}/logo/logo_text_outline.png"
    image shlogo text = f"{sh_path}/logo/logo_text.png"
    image shlogo brokenquill = f"{sh_path}/logo/logo_brokenquill.png"

    # extra gui
    image white_vignette = f"{sh_path}/gui/white_vignette.png"
    image cg_frame = f"{sh_path}/gui/cg_frame.png"
    image cg_frame_locked = f"{sh_path}/gui/cg_frame_locked.png"

    # credits
    image sh_credits_overlay = f"{sh_path}/gui/credits/vignette_overlay.png"

    image sh_credits_text = Text(_("""
    {b}Backgrounds{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    Francis York Media Inc.
    deemur on Pixabay
    Zencare Group Inc.
    Jeremy Bishop on Unsplash
    StockSnap on Pixabay
    TUS PRESS
    Drobot Dean
    Harris' The San Francisco Steak Restaurant
    Christina Mueller
    B Lucava on Flickr
    Visit Inverness Loch Ness
    Highland News and Media Ltd.
    kanagawa-hotels.com
    TillTheMoneyRunsOut.com
    Loch Ness Gifts
    japan-property.jp
    SAKURA HOUSE CO., LTD.
    Loyola University Maryland
    Tokyo Furnished LLC
    OMOSHIRO RENT-A-CAR
    Baldwin Wallace University
    legendarysoulII
    Firefall
    whizvox
    \n\n
    {b}Sound Effects{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    EmpressKathryne on Pixabay
    CaganCelik on FreeSound
    bevibeldesign on FreeSound
    Kraftaggregat on FreeSound
    ShidenBeatsMusic on Pixabay
    leonelmail on FreeSound
    ellie.vanderlip on FreeSound
    Kelieon on YouTube
    Yuval on FreeSound
    Pagey1969 on FreeSound
    USBMED Ambiences Sound Library on FreeSound
    Ataraxy ASMR on YouTube
    Super Street Figher II
    Halo: Combat Evolved
    G.Lamont on FreeSound
    amszala on FreeSound
    Adam_Joseph on FreeSound
    PNMCarrieRailfan on FreeSound
    Juan_Merie_Venter on FreeSound
    plivesey on FreeSound
    mrrap4food on FreeSound
    megashroom on FreeSound
    aUREa on FreeSound
    yake01 on FreeSound
    theplax on FreeSound
    tim.kahn on FreeSound
    kwahmah_02 on FreeSound
    Robinhood76 on FreeSound
    magedu on FreeFound
    Eryliaa on Pixabay
    Universfield of Pixabay
    whizvox
    \n\n
    {b}Fonts{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    “QuinqueFive” by GGBotNet
    “Newsreader” by Production Type
    \n\n
    {b}Additional Writing{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    Guest Poster
    Celestial Caesar
    \n\n
    {b}Background Music{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    “Waltz in A Minor” by CalvinClavier on Pixabay
    “Concord (Cello arr.)” by Jiro Yoshioka
    \n\n
    {b}End Credits Song{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    {size=+10}Bloom{/size}
    Composed and Arranged by Castillerian
    \n\n
    {b}Event Art{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    ZenMaruki
    PrinceG07
    Salad1V
    Likhos
    legendarysoulII
    Paharaptor
    shiori887
    \n\n
    {b}Sprite Art{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    DIZZEN
    \n\n
    {b}Additional Art{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    nijo
    ShinyKerushi
    GoodFreePhotos.com
    Marius Oberholster of Pixabay
    \n\n
    {b}Sprite Edits{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    nijo
    ZenMaruki
    whizvox
    Guest Poster
    Celestial Caesar
    \n\n
    {b}Beta Testing{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    Guest Poster
    Celestial Caesar
    Melad
    ZenMaruki
    \n\n
    {b}Special Thanks{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    Celestial Caesar
    Ikariya
    Vladimir Hodakov
    nijo
    Grayest
    EurobeatJester
    Fleeting Heartbeat Studios
    Four Leaf Studios
    The Katawa Shoujo Community
    The Sisterhood Project Discord Server
    \n\n\n\n
    """), color="#FFF", text_align=0.5, xalign=0.9, size=42)

    image sh_credits_end = Text(_("""
    {b}Original Work{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    “Sisterhood” by Guest Poster
    \n\n
    {b}Directing, Administration{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    whizvox
    Guest Poster
    \n\n
    {b}Engineering, Project Lead{/b}
    {image=mods/sisterhood/gui/credits/section_underline.png}
    whizvox
    \n
    """), color="#FFF", text_align=0.5, xalign=0.5, size=42)

    image sh_credits = VBox(f"{sh_path}/logo/logo_title_credits.png", "sh_credits_text", "sh_credits_end")
