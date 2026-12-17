const d3=require('/tmp/libs/node_modules/d3'),tj=require('/tmp/libs/node_modules/topojson-client');
const t=JSON.parse(require('fs').readFileSync('counties.json'));
const f=tj.feature(t,t.objects.counties).features;
const proj=d3.geoAlbersUsa().scale(1300).translate([487.5,305]);
const g=d3.geoPath();
const out=[];
for(const c of f){const [x,y]=g.centroid(c); if(isNaN(x))continue; const p=proj.invert([x,y]); if(p) out.push({fips:c.id,lon:p[0],lat:p[1]});}
console.log(JSON.stringify(out));
