/* Ajustes de datos SOLO para la revista impresa.
   Se carga después de ../data.js y reemplaza campos de algunos productos.
   Cuando el catálogo online (data.js) incorpore estos mismos datos, este archivo se puede vaciar.

   SPG-160 / 161 / 162: características tomadas de los packagings
   (Orden Jotenfe Agosto 2026 / Standard Packaging / SPG-16x curvas.pdf). */
(function(){
  const AJ={
    "spg-160":{
      t:"Parlantes 2.0 USB · Alchemy Soundstream",
      sum:"Par de parlantes con gabinete símil madera, alimentados por USB y con entrada Jack 3,5 mm.",
      hl:[["3 × 2","W","Potencia"],["52","mm","Parlantes"],["USB","","Alimentación"]],
      g:[["Especificaciones",[["Sistema","2.0"],["Diámetro de parlantes","52 mm"],["Potencia","3 W × 2 (THD = 10 %)"],["Frecuencia","90 Hz – 20 kHz"],["Impedancia","4 Ω"],["Relación señal/ruido","≥ 60 dB"],["Alimentación","USB 5 V"],["Conexión","USB / Jack 3,5 mm"],["Gabinete","Símil madera"]]]],
      n:""
    },
    "spg-161":{
      t:"Parlante Bluetooth portátil · Alchemy Soundstream",
      sum:"Parlante inalámbrico compacto con cordón para colgar y batería de 500 mAh. En negro.",
      hl:[["500","mAh","Batería"],["10","m","Alcance"],["3","W","Potencia"]],
      g:[["Especificaciones",[["Conexión","Bluetooth"],["Alcance inalámbrico","10 m"],["Batería","500 mAh"],["Potencia","3 W"],["Voltaje","5 V"],["Frecuencia","100 Hz – 20 kHz"],["Relación señal/ruido","≥ 75 dB"],["Tamaño","75 × 39 × 109 mm"],["Formato","Portátil, con cordón"]]]],
      n:""
    },
    "spg-162":{
      t:"Barra de sonido RGB USB · Alchemy Soundbar",
      sum:"Barra de escritorio con doble parlante, efecto estéreo, frente de malla metálica y luz LED RGB. Alimentada por USB.",
      hl:[["6","W","Potencia"],["2 × 40","mm","Parlantes"],["RGB","","Luz"]],
      g:[["Especificaciones",[["Conexión","USB"],["Entrada de audio","Jack 3,5 mm"],["Potencia","6 W"],["Parlantes","2 × 40 mm, efecto estéreo"],["Modos de sonido","Music / Movie"],["Frecuencia","100 Hz – 20 kHz"],["Relación señal/ruido","≥ 75 dB"],["Frente","Malla metálica"],["Iluminación","LED RGB"],["Tamaño","388 × 64 × 64 mm"]]]]
    }
  };
  for(const p of window.GP||[]) if(AJ[p.s]) Object.assign(p,AJ[p.s]);
})();
