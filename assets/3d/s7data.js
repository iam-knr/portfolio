/* city, slug, tz label, utc offset hours, lat, lon, highlight, note */
window.PLACES = [
  ['Bangalore', 'digital-marketing-consultant-bengaluru', 'IST', 5.5, 12.97, 77.59, 1, ''],
  ['Kerala', 'digital-marketing-consultant-kerala', 'IST', 5.5, 10.0, 76.3, 1, 'new page'],
  ['Hyderabad', 'digital-marketing-consultant-hyderabad', 'IST', 5.5, 17.39, 78.49, 0, ''],
  ['Chennai', 'digital-marketing-consultant-chennai', 'IST', 5.5, 13.08, 80.27, 0, ''],
  ['Mumbai', 'digital-marketing-consultant-mumbai', 'IST', 5.5, 19.08, 72.88, 0, ''],
  ['Delhi NCR', 'digital-marketing-consultant-delhi-ncr', 'IST', 5.5, 28.61, 77.21, 0, ''],
  ['Pune', 'digital-marketing-consultant-pune', 'IST', 5.5, 18.52, 73.86, 0, ''],
  ['Kolkata', 'digital-marketing-consultant-kolkata', 'IST', 5.5, 22.57, 88.36, 0, ''],
  ['Ahmedabad', 'digital-marketing-consultant-ahmedabad', 'IST', 5.5, 23.02, 72.57, 0, ''],
  ['UAE', 'digital-marketing-consultant-uae', 'GST', 4, 25.2, 55.27, 0, ''],
  ['Saudi Arabia', 'digital-marketing-consultant-saudi-arabia', 'AST', 3, 24.71, 46.68, 0, ''],
  ['Qatar', 'digital-marketing-consultant-qatar', 'AST', 3, 25.29, 51.53, 0, ''],
  ['Oman', 'digital-marketing-consultant-oman', 'GST', 4, 23.59, 58.41, 0, ''],
  ['UK', 'digital-marketing-consultant-uk', 'GMT', 0, 51.5, -0.12, 0, ''],
  ['USA', 'digital-marketing-consultant-usa', 'ET', -5, 40.71, -74.0, 0, '']
];
window.clockAt = function (off, t) { var d = new Date(Date.UTC(2026, 11, 14, 10, 30) + t * 60000 + off * 3600000); return ('0' + d.getUTCHours()).slice(-2) + ':' + ('0' + d.getUTCMinutes()).slice(-2); };
