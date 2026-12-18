import fs from 'fs'; import * as topo from 'topojson-client'; import * as d3 from 'd3-geo';
const us=JSON.parse(fs.readFileSync('node_modules/us-atlas/states-10m.json'));
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-50m.json'));
const out={};
// USA lower 48 en caja 1920x1080 (margen)
const st=topo.feature(us,us.objects.states);
const l48={type:'FeatureCollection',features:st.features.filter(f=>!['02','15','72','60','66','69','78'].includes(f.id))};
let pr=d3.geoAlbersUsa().fitExtent([[260,160],[1660,940]],l48); let path=d3.geoPath(pr);
out.us_states=l48.features.map(f=>({id:f.id,name:f.properties.name,d:path(f)}));
const cen=n=>{const f=l48.features.find(f=>f.properties.name==n); return path.centroid(f)};
out.us_pins={fresno:pr([-119.79,36.74]),fresno2:pr([-119.70,36.80]),connecticut:pr([-72.7,41.6]),sanbernardino:pr([-117.29,34.11]),chicago:pr([-87.63,41.88]),texas:cen('Texas'),kentucky:cen('Kentucky'),plano:pr([-96.70,33.02]),louisville:pr([-85.76,38.25]),corbin:pr([-84.10,36.95]),wichita:pr([-97.34,37.69]),kansas:cen('Kansas'),detroit:pr([-83.05,42.33]),dallas:pr([-96.80,32.78])};
const C=topo.feature(w,w.objects.countries);
const get=n=>C.features.find(f=>f.properties.name==n);
// China
let chp=d3.geoMercator().fitExtent([[420,140],[1500,940]],get('China')); let cp=d3.geoPath(chp);
out.china=cp(get('China')); out.china_nb=C.features.filter(f=>['Mongolia','India','Russia','Kazakhstan','Vietnam','Laos','Myanmar','North Korea','South Korea','Japan','Taiwan','Nepal','Pakistan','Thailand'].includes(f.properties.name)).map(f=>cp(f)).filter(Boolean);
// México
let mxp=d3.geoMercator().fitExtent([[300,180],[1620,940]],get('Mexico')); let mp=d3.geoPath(mxp);
out.mexico=mp(get('Mexico')); out.mexico_nb=['United States of America','Guatemala','Belize','Honduras','El Salvador','Cuba'].map(n=>get(n)).filter(Boolean).map(f=>mp(f));
out.mx_pins={nuevo_leon:mxp([-100.31,25.67]),cdmx:mxp([-99.13,19.43]),guadalajara:mxp([-103.35,20.67])};
// Puerto Rico
let prp=d3.geoMercator().fitExtent([[360,330],[1560,760]],get('Puerto Rico')); out.puertorico=d3.geoPath(prp)(get('Puerto Rico'));
// mundo
let wp=d3.geoNaturalEarth1().fitExtent([[80,120],[1840,1000]],{type:'Sphere'}); let wpp=d3.geoPath(wp);
out.world=C.features.filter(f=>f.properties.name!=='Antarctica').map(f=>({n:f.properties.name,d:wpp(f)}));
out.world_pins={brasil:wp([-47.9,-15.8]),argentina:wp([-58.4,-34.6]),colombia:wp([-74.1,4.7]),chile:wp([-70.6,-33.4]),usa:wp([-98,39]),china:wp([104,35]),mexico:wp([-102,23]),uk:wp([-1.5,52.5]),shanghai:wp([121.47,31.23]),london:wp([-0.13,51.5]),cdmx:wp([-99.13,19.43]),spain:wp([-3.7,40.4])};
fs.writeFileSync('maps_es.json',JSON.stringify(out)); console.log('ok', Object.keys(out));
