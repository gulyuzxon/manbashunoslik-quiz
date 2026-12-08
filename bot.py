#!/usr/bin/env python3
# Manbashunoslik Quiz Bot — Telegram + kompyuterda ishlaydi.
# Python 3.10+ tavsiya etiladi.
import os
import random
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    ContextTypes
)

QUESTIONS = [
  {
    "n": 1,
    "q": "1. 1-ilmiy tarixiy asar kimga tegishli?",
    "opts": [
      "Fukidid",
      "Gerodot",
      "Strabon",
      "Diodor"
    ],
    "correct": 0
  },
  {
    "n": 2,
    "q": "2. O‘zbekistonda tarixshunoslik qachondan boshlandi?",
    "opts": [
      "XX asrning II yarmi",
      "XVIII asrning II yarmi",
      "XIX asrning II yarmi",
      "XX asrning I yarmi"
    ],
    "correct": 0
  },
  {
    "n": 3,
    "q": "3. Avestoning nechta kitobi yetib kelgan?",
    "opts": [
      "21",
      "5",
      "12",
      "32"
    ],
    "correct": 1
  },
  {
    "n": 4,
    "q": "4. Avestoning so‘zlar xazinasi nechta?",
    "opts": [
      "12.000.000",
      "25.000.000",
      "8.300.000",
      "32.000.000"
    ],
    "correct": 2
  },
  {
    "n": 5,
    "q": "5. “Avesto” tilidagi eng qadimiy qo‘lyozma qaysi yilga oid?",
    "opts": [
      "1023-yil",
      "1323-yil",
      "1300-yil",
      "323-yil"
    ],
    "correct": 1
  },
  {
    "n": 6,
    "q": "6. “Avesto”ni saqlashga oid tadqiq kimga tegishli?",
    "opts": [
      "X.Xambach",
      "R.Urazova",
      "A.Qayum",
      "M.Ishoqov"
    ],
    "correct": 0
  },
  {
    "n": 7,
    "q": "7. “Avesto”ni ilk ilmiy o‘rgangan olim kim?",
    "opts": [
      "X.Xambach",
      "A.Qayum",
      "Tomas Xayd",
      "M.Ishoqov"
    ],
    "correct": 2
  },
  {
    "n": 8,
    "q": "8. “Sharqning muqaddas kitoblari” asari muallifi kim?",
    "opts": [
      "M.Myuller",
      "X.Xambach",
      "M.Ishoqov",
      "Tomas Xayd"
    ],
    "correct": 0
  },
  {
    "n": 9,
    "q": "9. “Avesto”ning mukammal tarjimasini kim yaratadi?",
    "opts": [
      "F.Volf",
      "Anketil Dyupperon",
      "Tomas Xayd",
      "M.Myuller"
    ],
    "correct": 0
  },
  {
    "n": 10,
    "q": "10. Rus avestoshunosligi qachondan boshlangan?",
    "opts": [
      "XX asrning II yarmi",
      "XX asrning I yarmi",
      "XIX asrning II yarmi",
      "XVIII asrning II yarmi"
    ],
    "correct": 2
  },
  {
    "n": 11,
    "q": "11. O‘zbekistonda avestoshunoslik qachondan boshlangan?",
    "opts": [
      "XX asr 50-yillari",
      "XIX asrning II yarmi",
      "XX asrning I yarmi",
      "XVIII asrning II yarmi"
    ],
    "correct": 0
  },
  {
    "n": 12,
    "q": "12. Behistun yozuvlari qaysi yillarni yoritgan?",
    "opts": [
      "Mill.avv 523-321-yillar",
      "Mill.avv 623-521-yillar",
      "Mill.avv 523-521-yillar",
      "Mill.avv 623-621-yillar"
    ],
    "correct": 2
  },
  {
    "n": 13,
    "q": "13. Behistun yozuvlari to‘liq o‘qib chiqqan ossuriyashunoslik fani asoschisi kim?",
    "opts": [
      "Tomas Xayd",
      "X.Xambach",
      "Genri Roulinson",
      "M.Myuller"
    ],
    "correct": 2
  },
  {
    "n": 14,
    "q": "14. Doro I ning qoyatosh yozuvlari qayerdan topilgan?",
    "opts": [
      "Hamadan yaqinida",
      "Kirmonshoh va Hamadon shaharlari oralig‘ida",
      "Suza yaqinida",
      "Persopoldan 5 km uzoq"
    ],
    "correct": 0
  },
  {
    "n": 15,
    "q": "15. Qaysi arman tarixchisi Sosoniylarning Xurosonga yurishida ishtirok etgan?",
    "opts": [
      "Movses Xorenatsi",
      "Yegeshi",
      "Lazar Parpetsi",
      "Favstos Buzand"
    ],
    "correct": 1
  },
  {
    "n": 16,
    "q": "16. Vizantiya manbalaridagi oq xunnlar davlati qaysi davlatga to‘g‘ri keladi?",
    "opts": [
      "Sosoniylar",
      "Xioniylar",
      "Kidariylar",
      "Eftallar"
    ],
    "correct": 3
  },
  {
    "n": 17,
    "q": "17. Qaysi manbada haytal etnonimi tarzda eftallar tilga olinadi?",
    "opts": [
      "Hind",
      "Arman",
      "Xitoy",
      "Arab"
    ],
    "correct": 2
  },
  {
    "n": 18,
    "q": "18. Eftallar tarixini o‘rganish qachondan boshlanadi?",
    "opts": [
      "XX asrning I yarmi",
      "XVII asr oxiri",
      "XIX asrning II yarmi",
      "XX asr 50-yillari"
    ],
    "correct": 1
  },
  {
    "n": 19,
    "q": "19. O‘rxun bitiktoshini kim o‘qigan?",
    "opts": [
      "N.M.Yadrinsev",
      "S.Remezov",
      "V.Radlov",
      "V.Tomson"
    ],
    "correct": 3
  },
  {
    "n": 20,
    "q": "20. Kultegin bitiktoshini kim o‘qigan?",
    "opts": [
      "S.Remezov",
      "N.M.Yadrinsev",
      "V.Tomson",
      "V.Radlov"
    ],
    "correct": 3
  },
  {
    "n": 21,
    "q": "21. Turk-yosh uylanmagan jangchi deb tarjima qilgan olim kim?",
    "opts": [
      "Kosho-Saydam bitiktoshi",
      "L.N.Gumilyov",
      "Xitoycha",
      "S.P.Tolstov"
    ],
    "correct": 3
  },
  {
    "n": 22,
    "q": "22. Al-Xorazmiyning tarixiy asarini aniqlang",
    "opts": [
      "Kitob at-tarix",
      "“Tarixi ar-rasul-val-muluk”",
      "Tarixi ba’lamiy",
      "“Tarixi Tabariy”"
    ],
    "correct": 0
  },
  {
    "n": 23,
    "q": "23. Ptolemeyning “Geografiya”si asosida yozilgan asarni aniqlang",
    "opts": [
      "“Tarixi ar-rasul-val-muluk”",
      "Kitob at-tarix",
      "Kitob surat ul-arz",
      "“Tarixi Tabariy”"
    ],
    "correct": 2
  },
  {
    "n": 24,
    "q": "24. Tarixi Jahonkushoy asar muallifi kim?",
    "opts": [
      "Alouddin Otamalik ibn Bahouddin al-Juvayniy",
      "Shahobiddin Muhammad an-Nasaviy",
      "Xurshoh ibn Qubod al-Husayniy",
      "Fazlulloh Abul-Xayr Rashididdin Hamadoniy"
    ],
    "correct": 0
  },
  {
    "n": 25,
    "q": "25. Xitoy rohibi Chan-chun haqidagi “Turkiston o‘lkasi XIII asrda” (Xitoy sayohatchisining hikoyasi asosida) maqolasi muallifi kim?",
    "opts": [
      "Arends",
      "Verxovskiy",
      "Xetagurov",
      "Bartold"
    ],
    "correct": 3
  },
  {
    "n": 26,
    "q": "26. Bo‘riboy Ahmedov, Naim Nurqulov, Mahmud Hasaniy tomonlaridan tarjima qilingan asar qaysi?",
    "opts": [
      "Kitob surat ul-arz",
      "Kitob at-tarix",
      "“To‘rt ulus tarixi”",
      "“Tarixi ar-rasul-val-muluk”"
    ],
    "correct": 2
  },
  {
    "n": 27,
    "q": "27. Ibn Xaldunni ilk tadqiq etgan olim kim?",
    "opts": [
      "Silvestr de Sasi",
      "Verxovskiy",
      "Bartold",
      "Xetagurov"
    ],
    "correct": 0
  },
  {
    "n": 28,
    "q": "28. Ajoyib ul-maqdur fi tarixi Taymur asari qaysi muallif tomonidan yozilgan?",
    "opts": [
      "Ibn Xaldun",
      "Fazlulloh Abul-Xayr Rashididdin Hamadoniy",
      "Alouddin Otamalik ibn Bahouddin al-Juvayniy",
      "Ibn Arabshoh"
    ],
    "correct": 3
  },
  {
    "n": 29,
    "q": "29. Ajoyib ul-maqdur fi tarixi Taymur asari kim tomonidan o‘zbekchaga tarjima qilingan?",
    "opts": [
      "Mahmud Hasaniy",
      "Naim Nurqulov",
      "Bo‘riboy Ahmedov",
      "Ubaydulla Uvatov"
    ],
    "correct": 3
  },
  {
    "n": 30,
    "q": "30. “Buyuk Temurlangning hayoti va faoliyati” asari muallifi kim?",
    "opts": [
      "Ibn Xaldun",
      "Rui Gonsales de Klavixo",
      "Ibn Arabshoh",
      "Alouddin Otamalik ibn Bahouddin al-Juvayniy"
    ],
    "correct": 1
  },
  {
    "n": 31,
    "q": "31. “Ulug‘bek va uning davri” asari muallifi kim?",
    "opts": [
      "Xetagurov",
      "Verxovskiy",
      "Silvestr de Sasi",
      "Bartold"
    ],
    "correct": 3
  },
  {
    "n": 32,
    "q": "32. XVI-XIX asrlar tarixshunosligini kataloglashtirgan olim kim?",
    "opts": [
      "Verxovskiy",
      "A.A.Semyanov",
      "Xetagurov",
      "Bartold"
    ],
    "correct": 1
  },
  {
    "n": 33,
    "q": "33. “Boburnoma” ilk marta rus tiliga tarjima qachon qilingan?",
    "opts": [
      "1968-yil",
      "1986-yil",
      "1958-yil",
      "1993-yil"
    ],
    "correct": 2
  },
  {
    "n": 34,
    "q": "34. “Boburnoma” ilk marta o‘zbek tiliga tarjima qachon qilingan?",
    "opts": [
      "1993-yil",
      "1990-yil",
      "1988-yil",
      "1958-yil"
    ],
    "correct": 1
  },
  {
    "n": 35,
    "q": "35. 1509-1512-yillarda Bobur saroyida, 1512-1551-yillarda Andijon Sulton Sa’idxon saroyida xizmat qilgan shaxs kim?",
    "opts": [
      "Abdurahmon Tole",
      "Muhammada Haydar",
      "Muhammad ibn Buxoriy",
      "Muhammad Hakimxon"
    ],
    "correct": 1
  },
  {
    "n": 36,
    "q": "36. Muhammad Haydarning geografik turkiy asarini aniqlang",
    "opts": [
      "“Ulug‘bek va uning davri”",
      "Ajoyib ul-maqdur fi tarixi Taymur",
      "“Tarixi Rashidiy”",
      "“Jahonnoma”"
    ],
    "correct": 3
  },
  {
    "n": 37,
    "q": "37. Tazkira toifasiga kirgan asarni aniqlang",
    "opts": [
      "“Tarixi Rashidiy”",
      "“Muzakkiri ahbob”",
      "“Jahonnoma”",
      "“Ulug‘bek va uning davri”"
    ],
    "correct": 1
  },
  {
    "n": 38,
    "q": "38. Hasanxo‘ja Nisoriyning “Muzakkiri ahbob” asarida nechta shoir biografiyasi berilgan?",
    "opts": [
      "396",
      "256",
      "369",
      "288"
    ],
    "correct": 3
  },
  {
    "n": 39,
    "q": "39. Hofiz Tanish Buxoriyning “Sharafnomayi shohiy” qisqartmasi sifatida berilgan asar qaysi?",
    "opts": [
      "“Jahonnoma”",
      "“Muzakkiri ahbob”",
      "“Musaxxir ul-bilod”",
      "“Tarixi Rashidiy”"
    ],
    "correct": 2
  },
  {
    "n": 40,
    "q": "40. “Tavorihi guzida”, “Nusratnoma”, “Fathnoma” ga o‘xshash asar sifatida berilgan manba qaysi?",
    "opts": [
      "“Shayboniynoma”",
      "“Jahonnoma”",
      "“Muzakkiri ahbob”",
      "“Musaxxir ul-bilod”"
    ],
    "correct": 0
  },
  {
    "n": 41,
    "q": "41. Kamoliddin Binoiyga tegishli “Shayboniynoma” asarining nechta qo‘lyozmalari mavjud?",
    "opts": [
      "8",
      "7",
      "5",
      "6"
    ],
    "correct": 2
  },
  {
    "n": 42,
    "q": "42. “Abdullanoma” asari yana qaysi nom bilan ataladi?",
    "opts": [
      "“Jahonnoma”",
      "“Muzakkiri ahbob”",
      "“Musaxxir ul-bilod”",
      "“Sharafnomayi shohiy”"
    ],
    "correct": 3
  },
  {
    "n": 43,
    "q": "43. Hukmron tabaqa maqtalib, oddiy aholi chetlanilgan asar qaysi?",
    "opts": [
      "“Sharafnomayi shohiy”",
      "“Jahonnoma”",
      "“Muzakkiri ahbob”",
      "“Musaxxir ul-bilod”"
    ],
    "correct": 0
  },
  {
    "n": 44,
    "q": "44. “Abdullanoma” asari kim tomonidan muomalaga kiritilgan?",
    "opts": [
      "Bartold",
      "Verxovskiy",
      "Velyaminov-Zernov",
      "Xetagurov"
    ],
    "correct": 2
  },
  {
    "n": 45,
    "q": "45. Muhammad ibn Vali (Amir Xalotiy Kosoniy) tomonidan Ashtarxoniy Nodir Muhammadxon buyurtmasi asosida yozilgan asar qaysi?",
    "opts": [
      "“Bahr ul-asror”",
      "“Sharafnomayi shohiy”",
      "“Musaxxir ul-bilod”",
      "“Muzakkiri ahbob”"
    ],
    "correct": 0
  },
  {
    "n": 46,
    "q": "46. Xiva xonligi tarixiy manbalarining o‘ziga xos xususiyati nima?",
    "opts": [
      "Siyosiy tuzum yoritilganligi",
      "Fantastik yoritilganligi",
      "Asosan o‘zbek tilida yoritilganligi",
      "Faqat Xiva xonligi yoritilganligi"
    ],
    "correct": 2
  },
  {
    "n": 47,
    "q": "47. Turkman muammolari, shayxlari, beklarining iltimosi bilan yozilgan asar qaysi?",
    "opts": [
      "“Bahr ul-asror”",
      "Shajarayi tarokima",
      "“Sharafnomayi shohiy”",
      "Shajarayi turk"
    ],
    "correct": 1
  },
  {
    "n": 48,
    "q": "48. Shajarayi tarokimaning tanqidiy matni va ruscha tarjimasi kim tomonidan tayyorlangan?",
    "opts": [
      "Bartold",
      "Xetagurov",
      "Velyaminov-Zernov",
      "A.N.Kononov"
    ],
    "correct": 3
  },
  {
    "n": 49,
    "q": "49. Xorazmning XVI-XVII asr I yarmidagi ijtimoiy-siyosi tarixi yoritilgan asar qaysi?",
    "opts": [
      "“Sharafnomayi shohiy”",
      "“Bahr ul-asror”",
      "Shajarayi tarokima",
      "Shajarayi turk"
    ],
    "correct": 3
  },
  {
    "n": 50,
    "q": "50. 18 ta tarixiy asar asosida yozilgan asarni aniqlang",
    "opts": [
      "Shajarayi tarokima",
      "Shajarayi turk",
      "“Sharafnomayi shohiy”",
      "“Bahr ul-asror”"
    ],
    "correct": 1
  },
  {
    "n": 51,
    "q": "51. Kimning topshirig‘i bilan “Firdavs ul-iqbol” asari yaratilgan?",
    "opts": [
      "Eltuzarxon",
      "Nasrulloxon",
      "Muhammad Rahimxon I",
      "Abulg‘oziy"
    ],
    "correct": 0
  },
  {
    "n": 52,
    "q": "52. “Riyoz ud-davla” (Davlatning Jannat bog‘i), “Zubdat at-tavorix”(Tarixlar sarasi), “Jome’ ul-voqeoti sultoniy” (Sulton voqealarining majmuasi), “Gulshan ud-davlat” (Davlat gulshani) asarlar muallifini aniqlang",
    "opts": [
      "Kamoliddin Binoiy",
      "Abulg‘oziy",
      "Ogahiy",
      "Munis"
    ],
    "correct": 2
  },
  {
    "n": 53,
    "q": "53. Ravzat us-safo, Zafarnoma (Ali Yazdiy), Tabaqoti Akbariy (Nizomuddin Ahmad Hiraviy) asar tarjimalari bilan ishlagan olimni aniqlang",
    "opts": [
      "Ogahiy",
      "Munis",
      "Abulg‘oziy",
      "Kamoliddin Binoiy"
    ],
    "correct": 1
  },
  {
    "n": 54,
    "q": "54. Firdavs ul-iqbol tarkibini aniqlang",
    "opts": [
      "Muqaddima va 7 bob",
      "Muqaddima va 5 bob",
      "Muqaddima va 4 bob",
      "Muqaddima va 8 bob"
    ],
    "correct": 1
  },
  {
    "n": 55,
    "q": "55. 2 qismli Rahimqulixon (1843-1846) voqealari tasvirlangan asar qaysi?",
    "opts": [
      "“Zubdat at-tavorih”",
      "Shajarayi turk",
      "“Bahr ul-asror”",
      "“Riyoz ud-davla” (Davlatning Jannat bog‘i)"
    ],
    "correct": 0
  },
  {
    "n": 56,
    "q": "56. Asfandiyorxon topshirig‘i bilan yozilgan asarni aniqlang",
    "opts": [
      "“Zubdat at-tavorih”",
      "Xorazm tarixi",
      "Shajarayi Xorazmshohiy",
      "“Riyoz ud-davla” (Davlatning Jannat bog‘i)"
    ],
    "correct": 2
  },
  {
    "n": 57,
    "q": "57. Esdaliklar, “To‘raxonim”, Muntaxib ul-voqeot asarlari muallifi kim?",
    "opts": [
      "Abulg‘oziy",
      "Ogahiy",
      "Munis",
      "Sayyid To‘ra Kamyob"
    ],
    "correct": 3
  },
  {
    "n": 58,
    "q": "58. Shayboniy tavalludidan O‘zbeklar Samarqandni egallaguncha davrni yoritgan Mahmud Sulton buyrug‘i bilan yozilgan asarni aniqlang",
    "opts": [
      "Shajarayi Xorazmshohiy",
      "Fathnoma",
      "Xorazm tarixi",
      "“Zubdat at-tavorih”"
    ],
    "correct": 1
  },
  {
    "n": 59,
    "q": "59. Qaysi asarning Toshkent nusxasida 9 ta miniatura mavjud?",
    "opts": [
      "Fathnoma",
      "Xorazm tarixi",
      "“Zubdat at-tavorih”",
      "Shajarayi Xorazmshohiy"
    ],
    "correct": 0
  },
  {
    "n": 60,
    "q": "60. Sovetlar davrida XX asr 20-30-yillarda Xorazm bosib olinish haqidagi qarashlar qanday edi?",
    "opts": [
      "Qisman jaholat",
      "Mutlaq jaholat",
      "Bosib olish o‘rniga “o‘z ixtiyoriga ko‘ra qo‘shib olinishi”",
      "Rossiyaga qo‘shib olinishi progressive fakt"
    ],
    "correct": 1
  },
  {
    "n": 61,
    "q": "61. Xivada qozilik hujjatlari bilan ishlagan olim qaysi?",
    "opts": [
      "Ahmadjonov",
      "Munirov",
      "Ziyoyev",
      "Karimov"
    ],
    "correct": 3
  },
  {
    "n": 62,
    "q": "62. Qo‘qon xonligi tarixshunosligining o‘ziga xos ahamiyati",
    "opts": [
      "Asosan o‘zbek tilida yoritilganligi",
      "Fantastik yoritilganligi",
      "Ishtirokchilarning guvohligi",
      "Siyosiy tuzum yoritilganligi"
    ],
    "correct": 2
  },
  {
    "n": 63,
    "q": "63. Qo‘qon xonligi tarixshunosligiga oid asarlar soni nechta?",
    "opts": [
      "1000 dan ortiq",
      "36 ta",
      "400 dan ortiq",
      "40 dan ortiq"
    ],
    "correct": 3
  },
  {
    "n": 64,
    "q": "64. Qaysi asarda Qo‘qon xonligi “Minglar saltanati” deb ataladi?",
    "opts": [
      "“Umarnoma”",
      "Ansob as-salotin va tavorix al-havoqin",
      "Tarixi jahonnomayi",
      "“Muntaxab at-tavorih”"
    ],
    "correct": 3
  },
  {
    "n": 65,
    "q": "65. Malik ush-shuaro unvoni sohibi kim?",
    "opts": [
      "Abdulkarim Fazliy Namongoniy",
      "Muhammad Hakimxon To‘ra",
      "Mulla Avaz Muhammad",
      "Mirzo Olim Mushrif"
    ],
    "correct": 0
  },
  {
    "n": 66,
    "q": "66. “Muqaddima va 42 bob, lekin yakunlovchi qism mavjud emas” ushbu ta’rif qaysi asarga tegishli?",
    "opts": [
      "“Muntaxab at-tavorih”",
      "Ansob as-salotin va tavorix al-havoqin",
      "Tarixi jahonnomayi",
      "“Umarnoma”"
    ],
    "correct": 3
  },
  {
    "n": 67,
    "q": "67. Mirzo Olim Mushrif tomonidan yozilgan asar qaysi?",
    "opts": [
      "“Umarnoma”",
      "Ansob as-salotin va tavorix al-havoqin",
      "“Muntaxab at-tavorih”",
      "Tarixi jahonnomayi"
    ],
    "correct": 1
  },
  {
    "n": 68,
    "q": "68. “Yangicha yondashuv asosida yozadi. Hatto, A.Kundan maslahatlar olgan” kimga tegishli ta’rif?",
    "opts": [
      "Muhammad Solih Qoraxo‘ja o‘g‘li",
      "Abdulkarim Fazliy Namongoniy",
      "Muhammad Hakimxon To‘ra",
      "Mulla Avaz Muhammad"
    ],
    "correct": 0
  },
  {
    "n": 69,
    "q": "69. Toshkent va shimoliy hududlar haqida va Qozoq va qirg‘iz etnoslarning integratsiyasini yoritgan asar qaysi?",
    "opts": [
      "Tarixi jahonnomayi",
      "“Muntaxab at-tavorih”",
      "Xulosat ul-ahvol",
      "Ansob as-salotin va tavorix al-havoqin"
    ],
    "correct": 2
  },
  {
    "n": 70,
    "q": "70. Qo‘qon tarixnavisligi tadqiq boshlanishini aniqlang",
    "opts": [
      "XIX asrning 60-80-yillarida",
      "XX asrning 60-80-yillarida",
      "XX asrning 70-90-yillarida",
      "XX asrning 20-40-yillarida"
    ],
    "correct": 1
  },
  {
    "n": 71,
    "q": "71. Qoraqalpoqlarning XVI asr tarixshunosligiga oid asar qaysi?",
    "opts": [
      "“Shayboniynoma” va “Shajarayi turk”",
      "Ansob as-salotin va tavorix al-havoqin",
      "Tarixi jahonnomayi",
      "“Muntaxab at-tavorih”"
    ],
    "correct": 0
  },
  {
    "n": 72,
    "q": "72. Qaysi qoraqalpoq shoiri she’rlarida ijtimoiy tarix yoritilgan?",
    "opts": [
      "Jiyen Jirov",
      "Kunxo‘ja",
      "Ajiniyoz",
      "Berdaq"
    ],
    "correct": 1
  },
  {
    "n": 73,
    "q": "73. Qirg‘izlar tarixini muomalaga kiritgan olimlar kimlar?",
    "opts": [
      "Velyaminov-Zernov, Semyanov, Ivanov",
      "Bartold, Semyanov, Ivanov",
      "Xetagurov, Semyanov, Ivanov",
      "A.N.Kononov, Semyanov, Ivanov"
    ],
    "correct": 1
  },
  {
    "n": 74,
    "q": "74. “Kazaxskoye xanstvo vo vtoroy polovine XVI veka” tadqiqi muallifi kim?",
    "opts": [
      "M.Tursunova",
      "Semyanov",
      "Ivanov",
      "Abuseitova"
    ],
    "correct": 3
  },
  {
    "n": 75,
    "q": "75. Qirg‘izlarning XVI asr tarixiga oid yagona manba qaysi?",
    "opts": [
      "Tazkirai Xo‘ja Muhammad Sharif",
      "Tarixi jahonnomayi",
      "Tarixi Rashidiy",
      "“Muntaxab at-tavorih”"
    ],
    "correct": 2
  },
  {
    "n": 76,
    "q": "76. “O‘zbekistonning yangi tarix markazi” qachon tashkil etildi?",
    "opts": [
      "1994-yil",
      "1993-yil",
      "1996-yil",
      "1998-yil"
    ],
    "correct": 2
  },
  {
    "n": 77,
    "q": "77. Qachon Til, adabiyot va tarix instituti qoshida qachon Tarix va arxeologiya instituti tashkil etildi?",
    "opts": [
      "1943-yil",
      "1952-yil",
      "1962-yil",
      "1953-yil"
    ],
    "correct": 0
  }
]
SECTIONS = {
    "1": (1, 26),
    "2": (27, 52),
    "3": (53, 77),
}
SESSIONS = {}

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
log = logging.getLogger(__name__)

def main_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("1-qism: 1–26", callback_data="section:1")],
        [InlineKeyboardButton("2-qism: 27–52", callback_data="section:2")],
        [InlineKeyboardButton("3-qism: 53–77", callback_data="section:3")],
    ])

def question_keyboard(q, uid):
    buttons = []
    for i, option in enumerate(q["shown_opts"]):
        buttons.append([InlineKeyboardButton(
            f"{'ABCD'[i]}. {option}", callback_data=f"answer:{uid}:{q['n']}:{i}"
        )])
    return InlineKeyboardMarkup(buttons)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum! 📚\nManbashunoslik fanidan quiz botiga xush kelibsiz.\n"
        "Bo‘limni tanlang. Testni istalgancha qayta ishlashingiz mumkin.",
        reply_markup=main_menu()
    )

async def show_question(chat, uid, context):
    session = SESSIONS.get(uid)
    if not session:
        return
    if session["pos"] >= len(session["items"]):
        total = len(session["items"])
        correct = session["score"]
        percent = round(correct * 100 / total) if total else 0
        await context.bot.send_message(
            chat_id=chat,
            text=(f"🏁 Test yakunlandi!\n\n"
                  f"To‘g‘ri javoblar: {correct}/{total}\n"
                  f"Natija: {percent}%\n\n"
                  "Qayta ishlash yoki boshqa qismni tanlash uchun tugmani bosing."),
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔁 Shu qismni qayta ishlash", callback_data=f"section:{session['section']}")],
                [InlineKeyboardButton("📚 Boshqa qismni tanlash", callback_data="menu")]
            ])
        )
        return

    q = session["items"][session["pos"]]
    letters = list(range(4))
    random.shuffle(letters)
    q["shown_map"] = letters
    q["shown_opts"] = [q["opts"][i] for i in letters]
    session["waiting"] = True
    await context.bot.send_message(
        chat_id=chat,
        text=f"❓ {q['q']}\n\nSavol {session['pos'] + 1}/{len(session['items'])}",
        reply_markup=question_keyboard(q, uid)
    )

async def callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    uid = query.from_user.id
    data = query.data

    if data == "menu":
        await query.message.reply_text("Bo‘limni tanlang:", reply_markup=main_menu())
        return

    if data.startswith("section:"):
        section = data.split(":")[1]
        start_n, end_n = SECTIONS[section]
        items = [dict(q) for q in QUESTIONS if start_n <= q["n"] <= end_n]
        random.shuffle(items)
        SESSIONS[uid] = {
            "section": section, "items": items, "pos": 0, "score": 0,
            "answered": set(), "waiting": True
        }
        await query.message.reply_text(
            f"✅ {section}-qism boshlandi. Savollar tartibi va javob variantlari aralashtiriladi."
        )
        await show_question(query.message.chat_id, uid, context)
        return

    if data.startswith("answer:"):
        parts = data.split(":")
        if len(parts) != 4:
            return
        _, owner, qnum, shown_index = parts
        if int(owner) != uid:
            await query.answer("Bu test boshqa foydalanuvchiga tegishli.", show_alert=True)
            return
        session = SESSIONS.get(uid)
        if not session or not session["waiting"]:
            await query.answer("Bu savolga javob berilgan yoki test tugagan.", show_alert=True)
            return
        q = session["items"][session["pos"]]
        if q["n"] != int(qnum):
            await query.answer("Bu eski savol tugmasi.", show_alert=True)
            return
        chosen_display = int(shown_index)
        original_choice = q["shown_map"][chosen_display]
        correct = original_choice == q["correct"]
        session["waiting"] = False
        if correct:
            session["score"] += 1
            message = "✅ To‘g‘ri javob!"
        else:
            correct_text = q["opts"][q["correct"]]
            message = f"❌ Noto‘g‘ri.\nTo‘g‘ri javob: {correct_text}"
        await query.edit_message_reply_markup(reply_markup=None)
        await query.message.reply_text(
            message,
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("➡️ Keyingi savol", callback_data="next")]
            ])
        )
        return

    if data == "next":
        session = SESSIONS.get(uid)
        if not session or session["waiting"]:
            return
        session["pos"] += 1
        session["waiting"] = True
        await show_question(query.message.chat_id, uid, context)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start — bo‘lim tanlash\n"
        "/help — yordam\n"
        "/start — bosh menyu va test bo‘limlari\n\n"
        "Bot serverda ishlayotgan bo‘lsa, telefondan istalgan payt foydalanishingiz mumkin."
    )

def main():
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise SystemExit(
            "BOT_TOKEN topilmadi. Windows CMD oynasida:\n"
            'set BOT_TOKEN=BotFather_BERGAN_TOKEN\n'
            "so‘ng python manbashunoslik_quiz_bot.py buyrug‘ini bajaring."
        )
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(callback))
    print("Bot ishga tushdi. To‘xtatish uchun Ctrl+C bosing.")
    app.run_polling()

if __name__ == "__main__":
    main()
