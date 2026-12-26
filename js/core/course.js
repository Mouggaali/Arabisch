// De cursussen van de app. Elke cursus heeft een eigen inhoudsmap, een eigen voortgang en een eigen tempo.
// Deze module kent geen browser (ook gebruikt door tools/). De gekozen cursus staat in store.js (`course`).

export const COURSES = {
  fusha: {
    id: 'fusha',
    naam: 'Fusha',
    voluit: 'Fusha Arabisch',
    ar: 'الْفُصْحى',
    kort: 'Standaard Arabisch: de taal van boeken, nieuws en formele gesprekken, in de hele Arabische wereld.',
    doel: 'Van nul naar B1 in 3 jaar',
    base: 'content/',
    plan: 'leerplan.md',
    prefix: '',
    sleutel: 'arabisch.v1', // bestaande voortgang blijft zo behouden
    dialect: 'fusha',
    // Begroeting op Vandaag: [Arabisch, uitspraak]
    groet: { ochtend: ['صَباحُ الْخَيْرِ', 'ṣabāḥu l-ḫayr'], middag: ['مَرْحَبًا', 'marḥaban'], avond: ['مَساءُ الْخَيْرِ', 'masāʾu l-ḫayr'] },
    tempo: 1.5, // eenheden per kalenderweek: 228 in 3 jaar, vakanties meegerekend
  },
  darija: {
    id: 'darija',
    naam: 'Darija',
    voluit: 'Marokkaans Darija',
    ar: 'الدارجة',
    kort: 'De spreektaal van Marokko: thuis, op straat, op de souk en in berichten.',
    doel: 'Van nul naar B1 in 2 jaar',
    base: 'content/darija/',
    plan: 'leerplan-darija.md',
    prefix: 'da-', // voor alle id's, zodat ze nooit botsen met die van Fusha
    sleutel: 'arabisch.darija.v1',
    dialect: 'darija',
    groet: { ochtend: ['صباح الخير', 'ṣbāḥ l-xīr'], middag: ['سلام', 'slām'], avond: ['مسا الخير', 'msa l-xīr'] },
    tempo: 1.3, // 132 in 2 jaar
  },
};
