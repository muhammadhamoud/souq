
in this project there are posts that have been collected from facebook, the post contains data and images. 
as follows:

  {
  "post_id": "975462391784623",
  "group_name": "عقارات اللاذقية بيع..شراء..اجار",
  "author_name": "ليمار الجردي",
  "author_url": "https://www.facebook.com/groups/643159293653115/user/100079626147645/",
  "timestamp": null,
  "content": "مكتب ليلا لتجارة العقارات \nللبيع ... أرض زراعيه بالريف الشمالي \nالاذقيه ..طريق كسب الاذقيه \nالموقع الدروقيات مقابل مقام السيدة العذراء \nالمساحه 12 دونم زيتون منتج \nالملكيه طابو 2400 سهم \nمخدمه ..طريق نظاميه .بئر ماء 90 م \nتبعد عن استراد كسب الاذقيه 1كم \nمخدمه بالكهرباء \nوعن مدينه اللاذقيه 20 كم \nزيتون منتج واطلاله اربع اتجاهات \nتصلح للاستثمار في اي مشروع كان \nيوجد ميول بسيط نهايه الأرض\nالمساحه الأكبر متساويه \nالعقد من المالك \nالبازار مع المالك \nللتواصل 0982734423\nواتس نفس الرقم See less",
  "post_url": "https://www.facebook.com/?__cft__[0]=AZYuoY1CxctZwuApsW8PPQaxBRjDI-HjVXhSQ8hQquIhWUwqqJc_cJ8rEN28s183DOEXJl0DDcC18TCl6nOBVNsUmp1oAiDVE7RCZH4l5Q_3NJ9kN64H1-g1qpM-T4NBpMRwdZioLWNf4rUPsnSeaMdrxNAiO_HLFTznme3Lm80r4ozs0nhhhD0jFD5RS2nY60dQ69TEhJHTpYlG78N1sSEPznO4i0K4i7g9X2XkIJ3xT60LL65d-LFoIH7EWvzre0H9hESuTFpujT_Ntcfnlrkw&__tn__=%2CO%2CP-R#?hbh",
  "reactions": null,
  "comments": null,
  "shares": null,
  "images": [
    "output\\975462391784623\\image_00.png",
    "output\\975462391784623\\image_01.png",
    "output\\975462391784623\\image_02.png",
    "output\\975462391784623\\image_03.png",
    "output\\975462391784623\\image_04.png"
  ],
  "video_screenshots": [],
  "scraped_at": "2026-06-01T06:54:58.837Z"
}


What i am intersted in to have a seeding data to feed the databases for lisiting whether 
vehicles, properties, jobs, classifed, those addes needs to collect data from the post informations and be used to feed the databases.

we need to have proper title fro all posts inside /output folder and should collect all useful information in excel file where we have to meet and match the model name as tab for each and every listinig. 

  "content": "مكتب ليلا لتجارة العقارات \nللبيع ... أرض زراعيه بالريف الشمالي \nالاذقيه ..طريق كسب الاذقيه \nالموقع الدروقيات مقابل مقام السيدة العذراء \nالمساحه 12 دونم زيتون منتج \nالملكيه طابو 2400 سهم \nمخدمه ..طريق نظاميه .بئر ماء 90 م \nتبعد عن استراد كسب الاذقيه 1كم \nمخدمه بالكهرباء \nوعن مدينه اللاذقيه 20 كم \nزيتون منتج واطلاله اربع اتجاهات \nتصلح للاستثمار في اي مشروع كان \nيوجد ميول بسيط نهايه الأرض\nالمساحه الأكبر متساويه \nالعقد من المالك \nالبازار مع المالك \nللتواصل 0982734423\nواتس نفس الرقم See less",

  you might find the phone number, whatsapp number, wither for sales, whether for rent, apartment, flat and Features & Amenities and bedrooms, bathroom, area and so on, i should be able to have all information, furthermore the images are storred within same folder that I need to add into excel as well to be used in the seed data to upload those images into the database.

  I want to check from phone number to be registered for the user to login with the username the phone nubmer and password the same phone number, however the number might need some clean up  as it does not contain the country code of 963, we need to remove the first zero and add it, using above example of data 0982734423 then should be added into excel as 963982734423 - if 963 with the lenght of phone number begger than your defined length then keep as is, if not then add 963.
, phone number is going to be username and the guest name can be found author_name and the governorate can be collected from the group name, below example اللاذقية

you can till from the listing "content" that there are many usefull information to include into database whether proerties, vechiles and so on that we need to extract as much data as possible, please use current data base model listing informations do you create your own and the column name in excel should equal to the column name in database. 


  "reactions": null, is going to be the number of views in our listing.



this project should utilize both folder backend/frontend while the changes should be under facebook folder, you can read backend django project to collect for me a clean data from the json files, to feed my models while continue considering loading the images as well, the output is going to be excel file with mutiple taps one tab per model and one python seeder command that can feed the excel and images into database. please ask questions if the above not clear? 




