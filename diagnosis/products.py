
# diagnosis/products.py

TOMATO_FERTILIZERS = [
    {
        "name": "NPK 19:19:19 Water-Soluble Fertilizer",
        "description": "Balanced nitrogen, phosphorus, and potassium for tomato nutrition.",
        "usage": "Use only when appropriate for the crop stage and nutrient needs.",
        "price": "Check current price",
        "url": "https://www.iffco.in/en/npk-19-19-19",
        "image": "images/npk-fertilizer.jpg",
    },
    {
        "name": "Calcium Nitrate Fertilizer",
        "description": "A source of calcium and nitrogen when these nutrients are needed.",
        "usage": "Use according to soil or plant analysis and the product label.",
        "price": "Check current price",
        "url": "https://www.iffco.in/en/calcium-nitrate-fertilisers",
        "image": "images/calcium-nitrate.jpg",
    },
    {
        "name": "Vermicompost",
        "description": "Organic soil amendment that contributes organic matter and nutrients.",
        "usage": "Use mature compost and account for its nutrient contribution.",
        "price": "Check current price",
        "url": "https://cartovolive.shop/product.php?slug=vermicompost",
        "image": "images/vermicompost.jpg",
    },
]

POTATO_FERTILIZERS = [
    {
        "name": "NPK Fertilizer",
        "description": "Provides essential nutrients for potato crop growth.",
        "usage": "Choose the formulation and application rate using soil-test results and local recommendations.",
        "price": "Check current price",
        "url": "https://www.balajifertilizer.in/product-page/wsf-19-19-19",
        "image": "images/npk-fertilizer.jpg",
    },
        {
        "name": "NPK Water-Soluble Fertilizer",
        "description": "Provides essential nutrients for potato crop growth.",
        "usage": "Choose the formulation and application rate using soil-test results and local recommendations.",
        "price": "Check current price",
        "url": "https://katyayanikrishidirect.com/products/katyayani-npk-19-19-19-100-water-soluble-fertilizer?variant=47363221225768&country=IN&currency=INR&utm_medium=product_sync&utm_source=google&utm_content=sag_organic&utm_campaign=sag_organic&utm_source=Google+Ads&gad_source=1&gad_campaignid=23095866127&gbraid=0AAAAAp-1zrjxsH8gQa3H8WQ7TOTSlsnlO&gclid=CjwKCAjw9PvWBhAxEiwAddzYyRryda6BhKPPTXx6Hq68mbQQbbf08YfvRmIK5KPbptt61Ov-0c7LCBoC9IYQAvD_BwE",
        "image": "images/npk-water-soluble.jpg",
    },
    {
        "name": "Potassium Nitrate Fertilizer",
        "description": "A potassium source when additional potassium is required.",
        "usage": "Apply only if indicated by crop nutrient requirements and local guidance.",
        "price": "Check current price",
        "url": "https://www.iffco.in/en/potassium-nitrate",
        "image": "images/potassium-nitrate.jpg",
    },
    {
        "name": "Vermicompost",
        "description": "Organic matter for improving soil structure.",
        "usage": "Use mature compost and account for its nutrient content.",
        "price": "Check current price",
        "url": "https://cartovolive.shop/product.php?slug=vermicompost",
        "image": "images/vermicompost.jpg",
    },
]

PEPPER_FERTILIZERS = [
    {
        "name": "NPK 19:19:19 Water-Soluble Fertilizer",
        "description": "A balanced source of major nutrients for pepper plants.",
        "usage": "Use only when suitable for the plant's growth stage and nutrient needs.",
        "price": "Check current price",
        "url": "https://www.iffco.in/en/npk-19-19-19",
        "image": "images/npk-fertilizer.jpg",
    },
    {
        "name": "Calcium Nitrate Fertilizer",
        "description": "Supplies calcium and nitrogen when required.",
        "usage": "Follow the product label and crop-specific nutrient guidance.",
        "price": "Check current price",
        "url": "https://www.iffco.in/",
        "image": "images/calcium-nitrate.jpg",
    },
    {
        "name": "Vermicompost",
        "description": "Organic soil amendment that adds organic matter.",
        "usage": "Use mature compost in accordance with crop requirements.",
        "price": "Check current price",
        "url": "https://cartovolive.shop/product.php?slug=vermicompost",
        "image": "images/vermicompost.jpg",
    },
]

FERTILIZER_PRODUCTS_BY_CROP = {
    "tomato": TOMATO_FERTILIZERS,
    "potato": POTATO_FERTILIZERS,
    "pepper": PEPPER_FERTILIZERS,
}

# Pesticide and disease-management products
PESTICIDE_PRODUCTS_BY_CROP = {
    "tomato": [
        {
            "name": "Neem-Based Plant Protection",
            "description": "A botanical option for certain insect pests. Check the product label for approved uses.",
            "image": "images/neem-pesticide.jpg",
            "url": "https://www.neemindia.com/product-category/paste-management/",
        },
        {
            "name": "Yellow Sticky Traps",
            "description": "Helps monitor and trap certain flying insect pests.",
            "image": "images/yellow-sticky-traps.jpg",
            "url": "https://agribegri.com/products/shop-hedo-eco-a4-size-yellow-sticky-trap-online.php?utm_term=&utm_campaign=Equipments_standard_shopping_31_01_26&utm_source=Google&utm_medium=cpc&hsa_acc=7428009962&hsa_cam=17668524651&hsa_grp=196602963286&hsa_ad=814450124609&hsa_src=g&hsa_tgt=pla-2500709285966&hsa_kw=&hsa_mt=&hsa_net=adwords&hsa_ver=3&gad_source=4&gad_campaignid=23524517434&gclid=CjwKCAjwi-zWBhAdEiwAqlRf-PwYvEnu-EvdqwGdhwioKxLFiiPEB8f8VATiNReQ9Zoshoxt72fvyhoCAAMQAvD_BwE",
        },
    ],
    "potato": [
        {
            "name": "Neem-Based Plant Protection",
            "description": "May help manage certain insect pests; it is not a treatment for every potato disease.",
            "image": "images/neem-pesticide.jpg",
            "url": "https://www.neemindia.com/product-category/paste-management/",
        },
          {
            "name": "Mancozeb 64% WP - ADAMA",
            "description": "Use monitoring and regular leaf inspection to identify disease progression.",
            "image": "images/Mancozeb-64-WP.jpg",
            "url": "https://manaagrimart.com/products/syscon-metalaxyl-8-plus-mancozeb-64-wp-adama?variant=2830499000003946151&srsltid=AU7gw4Vcr5noeXsfQXG9dr7TFJMlxhMiUXicgrSKc1mmPoy7waaL0udJRfo",
        },
        {
            "name": "Disease Monitoring Supplies",
            "description": "Use monitoring and regular leaf inspection to identify disease progression.",
            "image": "images/plant-monitoring.jpg",
            "url": "https://phytocom.co.in/index.php/diagnosis_kit?utm_source=chatgpt.com",
        },
        
    ],
    "pepper": [
        {
            "name": "Neem-Based Plant Protection",
            "description": "For certain insect pests only; follow the crop-specific product label.",
            "image": "images/neem-pesticide.jpg",
            "url": "https://www.neemindia.com/product-category/paste-management/",
        },
        {
            "name": "Yellow Sticky Traps",
            "description": "Helps monitor certain flying insect pests.",
            "image": "images/yellow-sticky-traps.jpg",
            "url": "https://agribegri.com/products/shop-hedo-eco-a4-size-yellow-sticky-trap-online.php?utm_term=&utm_campaign=Equipments_standard_shopping_31_01_26&utm_source=Google&utm_medium=cpc&hsa_acc=7428009962&hsa_cam=17668524651&hsa_grp=196602963286&hsa_ad=814450124609&hsa_src=g&hsa_tgt=pla-2500709285966&hsa_kw=&hsa_mt=&hsa_net=adwords&hsa_ver=3&gad_source=4&gad_campaignid=23524517434&gclid=CjwKCAjwi-zWBhAdEiwAqlRf-PwYvEnu-EvdqwGdhwioKxLFiiPEB8f8VATiNReQ9Zoshoxt72fvyhoCAAMQAvD_BwE",
        },
    ],
}


# Irrigation products and supplies
IRRIGATION_PRODUCTS_BY_CROP = {
    "tomato": [
        {
            "name": "Drip Irrigation Kit",
            "description": "Delivers water near the root zone and helps keep leaves dry.",
            "image": "images/drip-irrigation.jpg",
            "url": "https://www.amazon.in/Irrigation-Self-Watering-Automatic-Devices-Release/dp/B0GYCYX137?source=ps-sl-shoppingads-lpcontext&ref_=fplfs&psc=1&smid=A3NSH3SS9A4N2B",
        },
        {
            "name": "Soil Moisture Meter",
            "description": "Helps check soil moisture before watering.",
            "image": "images/soil-moisture-meter.jpg",
            "url": "https://www.amazon.in/Moisture-Tester-Acidity-Hydroponic-Gardening/dp/B0CL25JB4G/ref=asc_df_B0CL25JB4G?mcid=fd5a902934aa3106b47ca03e7d49e545&tag=googleshopdes-21&linkCode=df0&hvadid=709962222620&hvpos=&hvnetw=g&hvrand=13522414600581535457&hvpone=&hvptwo=&hvqmt=&hvdev=c&hvdvcmdl=&hvlocint=&hvlocphy=9197649&hvtargid=pla-2264209656679&psc=1&hvocijid=13522414600581535457-B0CL25JB4G-&hvexpln=0&gad_source=1",
        },
    ],
    "potato": [
        {
            "name": "Drip Irrigation Kit",
            "description": "Supports controlled watering. Avoid waterlogging and uneven moisture.",
            "image": "images/drip-irrigation.jpg",
            "url": "https://www.amazon.in/Irrigation-Self-Watering-Automatic-Devices-Release/dp/B0GYCYX137?source=ps-sl-shoppingads-lpcontext&ref_=fplfs&psc=1&smid=A3NSH3SS9A4N2B",
        },
        {
            "name": "Soil Moisture Meter",
            "description": "Helps monitor soil moisture to avoid overwatering.",
            "image": "images/soil-moisture-meter.jpg",
            "url": "https://www.amazon.in/Moisture-Tester-Acidity-Hydroponic-Gardening/dp/B0CL25JB4G/ref=asc_df_B0CL25JB4G?mcid=fd5a902934aa3106b47ca03e7d49e545&tag=googleshopdes-21&linkCode=df0&hvadid=709962222620&hvpos=&hvnetw=g&hvrand=13522414600581535457&hvpone=&hvptwo=&hvqmt=&hvdev=c&hvdvcmdl=&hvlocint=&hvlocphy=9197649&hvtargid=pla-2264209656679&psc=1&hvocijid=13522414600581535457-B0CL25JB4G-&hvexpln=0&gad_source=1",
        },
    ],
    "pepper": [
        {
            "name": "Drip Irrigation Kit",
            "description": "Provides targeted watering around pepper plant roots.",
            "image": "images/drip-irrigation.jpg",
            "url": "https://www.amazon.in/Irrigation-Self-Watering-Automatic-Devices-Release/dp/B0GYCYX137?source=ps-sl-shoppingads-lpcontext&ref_=fplfs&psc=1&smid=A3NSH3SS9A4N2B",
        },
        {
            "name": "Soil Moisture Meter",
            "description": "Helps guide watering according to soil conditions.",
            "image": "images/soil-moisture-meter.jpg",
            "url": "https://www.amazon.in/Moisture-Tester-Acidity-Hydroponic-Gardening/dp/B0CL25JB4G/ref=asc_df_B0CL25JB4G?mcid=fd5a902934aa3106b47ca03e7d49e545&tag=googleshopdes-21&linkCode=df0&hvadid=709962222620&hvpos=&hvnetw=g&hvrand=13522414600581535457&hvpone=&hvptwo=&hvqmt=&hvdev=c&hvdvcmdl=&hvlocint=&hvlocphy=9197649&hvtargid=pla-2264209656679&psc=1&hvocijid=13522414600581535457-B0CL25JB4G-&hvexpln=0&gad_source=1",
        },
    ],
}