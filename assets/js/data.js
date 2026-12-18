/* iTravel content data — prices and dates come from iTravel's own site and 2027 flyers. */
const U = (id, w = 1200) => `https://images.unsplash.com/photo-${id}?auto=format&fit=crop&w=${w}&q=72`;

window.IT = {
  wa: {
    holidays: "263772547877",   // +263 77 254 7877 (iTravel Holidays)
    club: "263720030199",       // 0720 030 199 (iTravel Club & Education)
  },
  email: "info@itravel.co.zw",
  U,
  packages: [
    { id: "dubai", name: "Dubai", place: "United Arab Emirates", region: "Middle East", styles: ["City break", "Family", "Couples"], nights: 5, stars: 4, price: 1600, img: "1512453979798-5ea266f8880c", blurb: "Skyline evenings, desert safari and Dubai's famous malls." },
    { id: "thailand", name: "Phuket & Bangkok", place: "Thailand", region: "Asia", styles: ["Beach & island", "City break", "Couples"], nights: 7, stars: 5, price: 2400, img: "1589394815804-964ed0be2eb5", blurb: "Island-hopping in Phuket, temples and street food in Bangkok." },
    { id: "zanzibar", name: "Zanzibar", place: "Tanzania", region: "Africa", styles: ["Beach & island", "Couples"], nights: 4, stars: 4, price: 1200, img: "1575999502951-4ab25b5ca889", blurb: "White sand, turquoise water and Stone Town spice-island culture." },
    { id: "malaysia", name: "Kuala Lumpur", place: "Malaysia", region: "Asia", styles: ["City break", "Family"], nights: 7, stars: 4, price: 2200, img: "1596422846543-75c6fc197f07", blurb: "Petronas Towers, rainforest escapes and multicultural food." },
    { id: "bali", name: "Bali", place: "Indonesia", region: "Asia", styles: ["Beach & island", "Couples", "Culture"], nights: null, stars: 4, price: 2800, img: "1537996194471-e657df975ab4", blurb: "Temples, rice terraces and laid-back island luxury." },
    { id: "mauritius", name: "Mauritius", place: "Indian Ocean", region: "Indian Ocean", styles: ["Beach & island", "Couples", "Family"], nights: 5, stars: 4, price: 2300, img: "1513415277900-a62401e19be4", blurb: "Lagoons, Le Morne and slow resort days by the sea." },
    { id: "capetown", name: "Cape Town", place: "South Africa", region: "Africa", styles: ["City break", "Family", "Culture"], nights: 5, stars: 4, price: 1400, img: "1580060839134-75a5edca2e99", blurb: "Table Mountain, the Winelands and the Atlantic seaboard." },
    { id: "hongkong", name: "Hong Kong Disneyland & Macau", place: "Hong Kong", region: "Asia", styles: ["Family", "City break"], nights: 6, stars: 5, price: 3000, img: "1536599018102-9f803c140fc1", blurb: "Disneyland days, Victoria Peak views and a hop to Macau." },
    { id: "seychelles", name: "Seychelles", place: "Indian Ocean", region: "Indian Ocean", styles: ["Beach & island", "Couples"], nights: 5, stars: 4, price: 2700, img: "1553829176-61484f865ac3", blurb: "Granite boulders, hidden coves and some of the world's best beaches." },
    { id: "japan", name: "Japan", place: "Asia", region: "Asia", styles: ["Culture", "City break"], nights: 7, stars: 4, price: 6500, img: "1526481280693-3bfa7568e0f3", blurb: "Tokyo energy, Mount Fuji and centuries-old tradition." },
    { id: "egypt", name: "Cairo, Luxor & Hurghada", place: "Egypt", region: "Africa", styles: ["Culture", "Beach & island"], nights: 6, stars: 4, price: 2680, img: "1503177119275-0aa32b3a9368", blurb: "The Pyramids, Nile temples and a Red Sea finish." },
    { id: "singapore", name: "Singapore", place: "Southeast Asia", region: "Asia", styles: ["City break", "Family"], nights: 5, stars: 5, price: 3000, img: "1525625293386-3f8f99389edd", blurb: "Marina Bay, Gardens by the Bay and Sentosa island." },
    { id: "doha", name: "Doha", place: "Qatar", region: "Middle East", styles: ["City break", "Family"], nights: 5, stars: 5, price: 2000, img: "1539475314840-751cecc1dacd", blurb: "Corniche walks, souqs and world-class museums." },
    { id: "srilanka", name: "Sri Lanka", place: "South Asia", region: "Asia", styles: ["Culture", "Beach & island"], nights: 6, stars: 4, price: 2200, img: "1566296314736-6eaac1ca0cb9", blurb: "Tea country by train, ancient cities and southern beaches." },
    { id: "vietnam", name: "Vietnam", place: "Southeast Asia", region: "Asia", styles: ["Culture", "Beach & island"], nights: 7, stars: 4, price: 2700, img: "1643029891412-92f9a81a8c16", blurb: "Ha Long Bay cruising, Hanoi lanes and Hoi An lanterns." },
    { id: "doha-maldives", name: "Doha & Maldives Combo", place: "Qatar & Maldives", region: "Indian Ocean", styles: ["Couples", "Beach & island"], nights: 7, stars: 5, price: 3500, img: "1573843981267-be1999ff37cd", blurb: "City lights in Doha, then overwater calm in the Maldives." },
  ],
  journeys2027: [
    { month: "February", n: "01", name: "Dubai", tag: "Skylines, shopping & desert experiences", dates: "19 – 26 Feb 2027", nights: 7, img: "1512453979798-5ea266f8880c" },
    { month: "April", n: "02", name: "Thailand", tag: "Bangkok & Phuket — city, culture & beach", dates: "14 – 21 Apr 2027", nights: 7, img: "1589394815804-964ed0be2eb5" },
    { month: "August", n: "03", name: "Zanzibar", tag: "Beaches, culture & luxury escape", dates: "05 – 12 Aug 2027", nights: 7, img: "1575999502951-4ab25b5ca889" },
    { month: "September", n: "04", name: "Bali", tag: "Island culture & luxury escape", dates: "15 – 22 Sep 2027", nights: 7, img: "1537996194471-e657df975ab4" },
    { month: "Oct – Nov", n: "05", name: "Europe Cruise", tag: "Schengen Mediterranean cruise — Greece, Italy & Malta", dates: "25 Oct – 6 Nov 2027", nights: 12, img: "1613395877344-13d4a8e0d49e" },
    { month: "November", n: "06", name: "Japan", tag: "Tradition, culture & modern wonders", dates: "15 – 26 Nov 2027", nights: 12, img: "1526481280693-3bfa7568e0f3" },
  ],
  edu2027: [
    { month: "April 2027", country: "Singapore", theme: "Innovation & Technology", img: "1525625293386-3f8f99389edd", points: ["Smart cities & digital innovation", "Global business & trade", "Sustainability & future living"] },
    { month: "May 2027", country: "France", theme: "Culture, Art & History", img: "1511739001486-6bfe10ce785f", points: ["Art, culture & heritage", "Museums & creative industries", "History & global influences"] },
    { month: "June 2027", country: "Italy", theme: "History, Art & Architecture", img: "1552832230-c0197dd311b5", points: ["Ancient history & civilisations", "Art, design & architecture", "Cultural heritage & creative arts"] },
    { month: "July 2027", country: "Germany", theme: "Innovation, Science & Industry", img: "1560969184-10fe8719e047", points: ["Engineering & industrial technology", "Science & applied innovation", "Renewable energy & sustainability"] },
    { month: "August 2027", country: "Spain", theme: "Culture, Architecture & Heritage", img: "1650964827770-421afa7960ac", points: ["World-renowned architecture", "Art, design & creative industries", "Rich culture & historical heritage"] },
    { month: "September 2027", country: "China", theme: "Technology & Global Business", img: "1538428494232-9c0d8a3ab403", points: ["Technology & innovation", "Manufacturing & industrial processes", "Global trade & entrepreneurship"] },
    { month: "October 2027", country: "Japan", theme: "Robotics, Innovation & Culture", img: "1526481280693-3bfa7568e0f3", points: ["Robotics & advanced technology", "Culture, tradition & modern living", "Innovation & research"] },
    { month: "November 2027", country: "Dubai, UAE", theme: "Business & Entrepreneurship", img: "1512453979798-5ea266f8880c", points: ["Global business & trade", "Entrepreneurship & innovation", "Urban development & smart cities"] },
    { month: "December 2027", country: "Denmark", theme: "Sustainability & Green Technology", img: "1620573697791-4ec33259833e", points: ["Sustainability & renewable energy", "Green innovation & clean technology", "Design, innovation & creative industries"] },
    { month: "Also available", country: "United Kingdom", theme: "Universities, Academic Exposure & History", img: "1533929736458-ca588d08c8be", points: ["University visits", "Academic exposure", "History & heritage"] },
    { month: "Also available", country: "Taiwan", theme: "Electronics & Industrial Innovation", img: "1598935898639-81586f7d2129", points: ["Electronics & semiconductors", "Industrial innovation", "Technology & culture"] },
  ],
  shirts: [
    { img: "shirt1", name: "Road Trip Rebel", line: "Adventure seeker · loves the open road" },
    { img: "shirt2", name: "Sassy Jetsetter", line: "Catch flights. Collect moments." },
    { img: "shirt3", name: "Last Minute Legend", line: "Spontaneous · passport always ready" },
    { img: "shirt4", name: "The Foodie", line: "Good food, bigger trips, happier me" },
    { img: "shirt5", name: "Wild at Heart", line: "Different paths, bigger stories" },
    { img: "shirt6", name: "Adrenaline Junkie", line: "More thrills, more views, same passport" },
    { img: "shirt7", name: "Safari Soul", line: "Wildlife · nature · discover" },
    { img: "shirt8", name: "Runner at Heart", line: "Cardio counts as sightseeing" },
    { img: "shirt9", name: "Budget Boss", line: "Big trips, smart spends, bigger stories" },
    { img: "shirt12", name: "The Island Lover", line: "Turquoise water and slow island days" },
    { img: "shirt11", name: "History Hunter", line: "Ancient places, real stories, timeless memories" },
    { img: "shirt10", name: "We Be Trippin'", line: "Boarding pass HRE → DXB · Memories: unlimited" },
  ],
};
