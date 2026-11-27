resid=[]
while True:

    menue=input("1.majlesi   2.sport  3.exit  :  ")
    match menue:
        case "1":
            while True:
                menue_majlesi=input("1.palto   2.kotvashalvar    3.li    4.exit  : ")
                match menue_majlesi:
                    case "1":
                        menue_rang_palto=input("1.abi  950   2.tosi  1,500   3.meshki  1,200   4.sefid  1,000   5.exit  :  ")
                        match menue_rang_palto:
                            case "1":
                                tedad_palto_abi=int(input("tedad : "))
                                total=(tedad_palto_abi*950)
                                print(f"{total:,}")
                                break
                            case "2":
                                tedad_palto_tosi=int(input("tedad : "))
                                total=(tedad_palto_tosi*1_500)
                                print(f"{total:,}")
                                break
                            case "3":
                                tedad_palto_meshki=int(input("tedad : "))
                                total=(tedad_palto_meshki*1_200)
                                print(f"{total:,}")   
                                break
                            case "4":
                                tedad_palto_sefid=int(input("tedad : "))
                                total=(tedad_palto_sefid*1_000)
                                print(f"{total:,}")
                                break
                            case "4":
                                break
                    case "2":
                        menue_rang_kotvashakvar=input("1.abi  2,950   2.tosi  3,500   3.meshki  3,200   4.sefid  3,000   5.exit  : ")
                        match menue_rang_kotvashakvar:
                            case "1":
                                tedad_kotvashakvar_abi=input("tedad : ")
                                total=(2_950*tedad_kotvashakvar_abi)
                                print(f"{total:,}")
                                break
                            case "2":
                                tedad_kotvashakvar_tosi=input("tedad : ")
                                total=(3_500*tedad_kotvashakvar_tosi)
                                print(f"{total:,}")
                                break
                            case "3":
                                tedad_kotvashakvar_meshki=input("tedad : ")
                                total=(3_200*tedad_kotvashakvar_meshki)
                                print(f"{total:,}")
                                break
                            case "4":
                                tedad_kotvashakvar_sefid=input("tedad : ")
                                total=(3_000*tedad_kotvashakvar_sefid)
                                print(f"{total:,}")
                                break
                            case "5":
                                break
                    case "3":
                        menue_rang_li=input("1.abi  950   2.tosi  1,500   3.meshki  1,200   4.sefid  1,000   5.exit  : ")            
                        match menue_rang_li:
                            case "1":
                                tedead_abi=int(input("tedad : "))
                                total=(950*tedead_abi)
                                print(f"{total:,}")
                                break
                            case '2':
                                tedead_tosi=int(input("tedad : "))
                                total=(1_500*tedead_tosi)
                                print(f"{total:,}")
                                break
                            case "3":
                                tedead_meshki=int(input("tedad : "))
                                total=(1_200*tedead_meshki)
                                print(f"{total:,}")
                                break
                            case "4":
                                tedead_sefid=int(input("tedad : "))
                                total=(1_000*tedead_sefid)
                                print(f"{total:,}")
                                break
                            case "5":
                                break
        case "2":
            while True:
                menue_sport=input("1.varzeshi    2.khanegi     3.exit  :  ")
                match menue_sport:
                    case "1":
                        menue_rang_varzeshi=input("1.abi  950   2.tosi  1,500   3.meshki  1,200   4.sefid  1,000   5.exit  : ")
                        match menue_rang_varzeshi:
                            case "1":
                                tedead_abi=int(input("tedad : "))
                                total=(950*tedead_abi)
                                print(f"{total:,}")
                                break
                            case "2":
                                tedead_tosi=int(input("tedad : "))
                                total=(1_500*tedead_tosi)
                                print(f"{total:,}")
                                break
                            case "3":
                                tedead_meshki=int(input("tedad : "))
                                total=(1_200*tedead_meshki)
                                print(f"{total:,}")
                                break
                            case "4":
                                tedead_sefid=int(input("tedad : "))
                                total=(1_000*tedead_sefid)
                                print(f"{total:,}")
                                break
                            case "5":
                                break
                    case "2":
                        menu_range_khanegi=input("1.abi  1_950   2.tosi  2,500   3.meshki  2,200   4.sefid  2,000   5.exit  : ")
                        match menu_range_khanegi:
                            case "1":
                                tedead_abi=int(input("tedad : "))
                                total=(1_950*tedead_abi)
                                print(f"{total:,}")
                                break
                            case "2":
                                tedead_tosi=int(input("tedad : "))
                                total=(2_500*tedead_tosi)
                                print(f"{total:,}")
                                break
                            case "3":
                                tedead_meshki=int(input("tedad : "))
                                total=(2_200*tedead_meshki)
                                print(f"{total:,}")
                                break   
                            case "4":
                                tedead_sefid=int(input("tedad : "))
                                total=(2_000*tedead_sefid)
                                print(f"{total:,}")
                                break
                            case "5":
                                break
        case "3":
            break