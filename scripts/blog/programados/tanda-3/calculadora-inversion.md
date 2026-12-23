=== media-aritmetica-y-geometrica-rentabilidad | Rentabilidad media: aritmética frente a geométrica
d: La media simple de rentabilidades exagera lo que has ganado. Cómo calcular la media geométrica y por qué la volatilidad abre la diferencia.
b: Cálculos
r: rentabilidad-anualizada-cagr-como-calcular, recuperar-una-perdida-del-30-por-ciento, calcular-rentabilidad-inversion
Si una inversión gana un 50 % un año y pierde un 50 % el siguiente, la rentabilidad media es del 0 %, pero **has perdido una cuarta parte de tu dinero**. La media que refleja lo que ha pasado con tu capital es la geométrica, no la aritmética.
## Las dos medias, paso a paso
La aritmética suma las rentabilidades y divide entre el número de años. La geométrica multiplica los factores de crecimiento, es decir, uno más cada rentabilidad, y saca la raíz correspondiente antes de restar uno.
Con tres años de +20 %, −20 % y +10 %:
- Aritmética: (20 − 20 + 10) / 3 = 3,33 % anual.
- Factores: 1,20 × 0,80 × 1,10 = 1,056.
- Geométrica: raíz cúbica de 1,056, menos 1 = 1,83 % anual.
De 10.000 € quedan 10.560 €. Si aplicaras el 3,33 % durante tres años esperarías unos 11.033 €, casi 500 € más de lo real.
## La volatilidad ensancha la distancia
Cuatro trayectorias de dos años con la misma media aritmética del 5 %:
| Año 1 | Año 2 | Capital final de 10.000 € | Media geométrica |
|---|---|---|---|
| +5 % | +5 % | 11.025 € | 5,00 % |
| +15 % | −5 % | 10.925 € | 4,52 % |
| +25 % | −15 % | 10.625 € | 3,08 % |
| +45 % | −35 % | 9.425 € | −2,92 % |
Cuanto más oscilan los resultados, más se separa lo que dice la media simple de lo que queda en la cuenta. Las dos medias solo coinciden cuando la rentabilidad es idéntica todos los años.
## Dónde te la puedes encontrar
Al leer un documento o una comparativa, fíjate en la expresión usada. Rentabilidad anualizada o TAE equivalente apuntan a la media geométrica. Una rentabilidad media sin más puede ser cualquiera de las dos. Si te dan las cifras año a año, puedes recalcularla tú en una hoja de cálculo multiplicando los factores, o con la función de media geométrica aplicada a esos factores, nunca a los porcentajes con signo.
Comprueba también que las cifras estén netas de gastos. Una media bruta, además de aritmética, puede quedar muy lejos de tu experiencia.
## Qué media usar al simular
Cuando introduces un porcentaje fijo en una calculadora de interés compuesto, el resultado supone que ese porcentaje se logra todos los años. Ese número debe entenderse como una rentabilidad geométrica. Si partes de una media aritmética de una serie muy volátil, sobrestimarás el capital final, y el error crece con el plazo: entre un 5 % y un 4 % durante 25 años, 10.000 € pasan de unos 33.864 € a unos 26.658 €.
La prudencia consiste en probar varios supuestos y no tomar ninguno como previsión. La rentabilidad pasada no asegura la futura, ni en media ni en orden.
> Regla rápida: para resumir lo ocurrido usa la geométrica; la aritmética solo describe el tamaño de un año típico.
## Un atajo para estimar la diferencia
Cuando las oscilaciones son moderadas, la media geométrica se parece a la aritmética menos la mitad de la varianza, que es el cuadrado de la volatilidad. Con una media aritmética del 6 % y una volatilidad del 15 %, la varianza es 0,0225 y su mitad algo más del 1,1 %, así que la geométrica rondaría el 4,9 %. Es una aproximación, no una ley exacta, pero explica por qué dos inversiones con la misma media simple pueden acabar de forma muy distinta: la que se mueve menos conserva más capital.
? ¿La media geométrica puede superar a la aritmética?
= No. Es siempre igual o inferior, y la igualdad solo se da cuando todas las rentabilidades son idénticas.
? ¿Sirve si he hecho aportaciones?
= Describe la evolución de la inversión, no tu resultado personal. Para este último necesitas una medida que tenga en cuenta fechas e importes, como la TIR.
f: cnmv
=== riesgo-secuencia-de-rentabilidades | Riesgo de secuencia: el orden de las rentabilidades
d: Al retirar dinero, sufrir las caídas al principio no es igual que al final. Ejemplo de cinco años con retiradas y formas de reducir el riesgo.
b: Riesgo
r: media-aritmetica-y-geometrica-rentabilidad, recuperar-una-perdida-del-30-por-ciento, horizonte-temporal-de-una-inversion
El riesgo de secuencia es el que corres cuando **las malas rentabilidades llegan mientras estás retirando dinero**. Dos carteras con los mismos resultados anuales, en distinto orden, pueden terminar con saldos muy diferentes. Sin aportaciones ni retiradas, en cambio, el orden no altera el resultado final.
## Un ejemplo de cinco años
Partes de 100.000 € y retiras 8.000 € al final de cada año. Las rentabilidades supuestas son −20 %, −10 %, +10 %, +15 % y +20 %.
| Orden | Sin retiradas | Retirando 8.000 € al año |
|---|---|---|
| Primero las caídas | 109.296 € | 57.582 € |
| Primero las subidas | 109.296 € | 75.514 € |
La misma media y los mismos porcentajes dejan casi 18.000 € de diferencia. Quien sufre las caídas al principio tiene que vender más participaciones a precios bajos para obtener el mismo dinero, y esas participaciones ya no están cuando llega la recuperación.
## Cuándo importa más
El periodo más delicado son los primeros años de retirada y los inmediatamente anteriores, porque el capital está cerca de su máximo y queda mucho tiempo por delante. Durante la fase de acumulación ocurre lo contrario: una caída temprana afecta a poco dinero y permite comprar más barato con las siguientes aportaciones.
También importa cuando tienes una fecha fija para gastar una cantidad grande, como la entrada de una vivienda.
## Cómo se puede amortiguar
No existe una forma de eliminarlo, pero sí de reducirlo, cada una con su coste:
- Mantener en opciones estables lo que vayas a gastar en los próximos años. A cambio, esa parte rendirá menos.
- Retirar un porcentaje del saldo y no una cifra fija. El capital aguanta más, pero tus ingresos varían.
- Recortar temporalmente gastos prescindibles tras un año malo.
- Contar con otros ingresos, como una pensión, que cubran lo básico.
- Rebalancear, de modo que las retiradas salgan de lo que mejor se ha comportado.
## Probarlo con tus cifras
En una hoja de cálculo, pon en cada fila el saldo inicial, el resultado del año, la retirada y el saldo final. Introduce una secuencia mala al principio, por ejemplo dos años de −15 %, y comprueba cuántos años duraría el dinero. Después inviértela. Un plan que solo funciona si los primeros años son buenos es frágil.
No olvides los impuestos. Al reembolsar un fondo o vender valores tributa la ganancia incluida en lo que sacas, así que para disponer de 8.000 € netos puede que tengas que retirar algo más.
> Idea clave: al retirar dinero, no basta con conocer la rentabilidad media; importa cuándo llega cada año.
## Las cuentas del primer escenario
Ver los dos primeros años ayuda a entenderlo. Con las caídas al principio, 100.000 € pasan a 80.000 € y, tras retirar, a 72.000 €. El segundo año bajan a 64.800 € y quedan en 56.800 €. A partir de ahí, incluso las subidas actúan sobre poco más de la mitad del capital inicial. En el orden inverso, el primer año termina en 112.000 € y el segundo en 120.800 €, de modo que las caídas posteriores encuentran una cartera con mucho más margen. La retirada es la misma; lo que cambia es la proporción que representa sobre lo que queda.
? ¿Afecta si no toco el dinero?
= No al resultado matemático final. Los factores anuales se multiplican y el orden no cambia el producto. Sí puede afectar a tus nervios y a tus decisiones.
? ¿La renta fija elimina este riesgo?
= Lo reduce si las fluctuaciones son menores, pero también puede caer, y una rentabilidad baja frente a la inflación agota el capital antes.
f: cnmv
=== regla-del-4-por-ciento-limitaciones | Regla del 4 %: cuánto capital pide y qué limitaciones
d: La regla del 4 % estima el capital para vivir de retiradas. Cómo se calcula, qué supone y por qué no se puede aplicar sin ajustes en España.
b: Planificación
r: riesgo-secuencia-de-rentabilidades, cuanto-necesito-ahorrar-para-independencia-financiera, rentabilidad-real-y-nominal
La regla del 4 % dice que podrías retirar el primer año **un 4 % del capital** y actualizar después esa cifra con la inflación. Equivale a necesitar 25 veces tu gasto anual. Es una referencia orientativa surgida de estudios con datos históricos de Estados Unidos, no una garantía.
## El cálculo del capital objetivo
| Gasto anual a cubrir | Al 3 % | Al 3,5 % | Al 4 % |
|---|---|---|---|
| 12.000 € | 400.000 € | 342.857 € | 300.000 € |
| 18.000 € | 600.000 € | 514.286 € | 450.000 € |
| 24.000 € | 800.000 € | 685.714 € | 600.000 € |
Bajar medio punto el porcentaje exige bastante más capital. Por eso conviene no tratar el 4 % como un número fijo.
## Qué supone la regla
- Un horizonte de unos 30 años, no de 50.
- Una cartera con una parte importante de renta variable y otra de renta fija.
- Que aceptas las caídas sin abandonar la estrategia.
- Que el futuro no será peor que los periodos estudiados.
Cambiar cualquiera de estos supuestos cambia la respuesta. Quien quiere retirarse a los 45 años tiene un plazo mucho más largo y debería ser más prudente.
## Impuestos y comisiones
El 4 % es bruto. Las comisiones se restan de la rentabilidad y, al vender, pagas impuestos por la ganancia incluida en cada retirada. Si de un reembolso de 18.000 € la mitad es ganancia, es decir, 9.000 €, la cuota con la escala del ahorro sería de 1.770 €, y te quedarían 16.230 €. El porcentaje de ganancia suele crecer con los años, y con él la parte que se lleva el impuesto.
## Cómo usarla con sentido
Empieza calculando tu gasto real y resta los ingresos que ya tendrás, como una pensión a partir de cierta edad o un alquiler. Si gastas 24.000 € y esperas cubrir 14.000 € por otra vía, la cartera solo necesita aportar 10.000 € anuales: 250.000 € al 4 %.
Después prueba con un porcentaje menor, y decide de antemano qué harás tras un mal año: congelar la subida por inflación, recortar un porcentaje los gastos prescindibles o generar algún ingreso. Una regla flexible resiste mejor que una rígida.
Por último, revisa el plan cada año. Una estimación hecha a los 40 no puede saber qué inflación, qué impuestos o qué salud tendrás a los 70.
> Consejo: úsala para fijar un orden de magnitud, no para decidir el día en que dejas de trabajar.
## Por qué no traducirla sin más a España
Los datos de partida corresponden a un mercado concreto y a un periodo determinado, con una inflación, unos impuestos y unos costes distintos de los tuyos. Además, el inversor español mide su gasto en euros: si buena parte de la cartera está en otras monedas, el cambio añade oscilaciones. Los gastos tampoco son lineales a lo largo de la vida. Puede haber años de más viajes, otros de reformas y, más adelante, costes de cuidados. Trata el resultado como el centro de un rango, por ejemplo entre el capital que sale al 3 % y el que sale al 4 %, y decide dónde situarte según lo rígidos que sean tus gastos y tu capacidad de generar ingresos.
? ¿Los 300.000 € incluyen mi vivienda?
= No. Solo cuenta el capital del que puedas retirar dinero. La casa en la que vives reduce gastos, pero no genera ingresos.
? ¿Se retira un 4 % del saldo cada año?
= En la formulación original no: se fija el importe el primer año y luego se ajusta por inflación. Retirar un porcentaje del saldo es otra estrategia, con ingresos variables.
f: cnmv, lirpf
=== cuanto-dura-el-dinero-retirando-cada-mes | Cuánto dura un capital si retiras dinero cada mes
d: Tabla de cuántos años duran 100.000 euros retirando 400, 500 o 700 al mes con distintos supuestos de rentabilidad, y efecto de la inflación.
b: Cálculos
r: regla-del-4-por-ciento-limitaciones, riesgo-secuencia-de-rentabilidades, simular-inversion-aportaciones-mensuales
Con **100.000 € y retiradas de 500 € al mes**, el dinero dura unos 16 años y 8 meses sin rentabilidad, algo más de 20 años con un 2 % y unos 27 años y medio con un 4 %. Son supuestos con rentabilidad constante, sin impuestos ni comisiones.
## Tabla de duración
| Retirada mensual | 0 % | 2 % | 4 % |
|---|---|---|---|
| 400 € | 20,8 años | 27 años | 44,9 años |
| 500 € | 16,7 años | 20,3 años | 27,6 años |
| 700 € | 11,9 años | 13,7 años | 16,2 años |
La rentabilidad alarga mucho la duración cuando la retirada es pequeña y apenas la cambia cuando es grande. La razón es que con retiradas altas el capital se consume antes de que los rendimientos puedan actuar.
## Para que no se agote nunca
En teoría, el capital no se consume si la retirada no supera los rendimientos. Con un 4 % anual y capitalización mensual, 100.000 € generan unos 333 € al mes. Retirar menos haría crecer el saldo; retirar más lo reduciría. Pero es un equilibrio sobre el papel: en una inversión real, los rendimientos varían y un mal comienzo puede romperlo.
## La inflación acorta el plazo
Los 500 € de hoy no comprarán lo mismo dentro de quince años. Con un 2 % de inflación supuesta, harían falta unos 673 € para mantener el mismo nivel de vida. Una forma sencilla de tenerlo en cuenta es calcular con la rentabilidad real: si esperas un 4 % y supones un 2 % de inflación, usa aproximadamente un 2 % y mantén la retirada en euros de hoy.
En la tabla, esa persona debería mirar la columna del 2 %, no la del 4 %.
## Impuestos al retirar
Cada reembolso o venta incluye una parte de tu propio dinero y otra de ganancia; solo la segunda tributa. Intereses y dividendos, en cambio, tributan enteros. Si necesitas 500 € netos, calcula la cuota aproximada y súmala a lo que sacas.
## Cómo hacer tu propio cálculo
Cada mes, multiplica el saldo por uno más la rentabilidad anual dividida entre doce y resta la retirada. Repite hasta llegar a cero. En una hoja de cálculo son dos columnas. Prueba tres escenarios: favorable, central y malo. Si en el malo el dinero se acaba antes de lo que necesitas, las opciones son retirar menos, empezar más tarde o contar con otros ingresos.
Conviene, además, dejar fuera del cálculo el colchón para imprevistos: un gasto extraordinario de 6.000 € sacado de la misma cuenta recorta el plazo.
> Ejemplo: a 500 € al mes sin rentabilidad, cada 6.000 € imprevistos restan un año entero.
## Retirar un porcentaje en vez de una cifra
Otra posibilidad es sacar cada año una parte fija del saldo, por ejemplo el 5 %. El dinero no llega nunca a cero por construcción, pero la cantidad que recibes sube y baja con el mercado. Con 100.000 € serían 5.000 € el primer año; si el saldo cae a 80.000 €, el siguiente serían 4.000 €. Solo es viable si tus gastos básicos están cubiertos por otra vía y puedes ajustar el resto. Muchas personas combinan ambos métodos: una cantidad mínima fija y un extra cuando el año ha sido bueno.
? ¿Qué pasa si subo la retirada cada año?
= El capital durará menos que en la tabla. Es lo que ocurre al ajustar por inflación, y conviene simularlo de forma expresa.
? ¿Sirve la tabla para 200.000 €?
= Sí, si doblas también las retiradas: con el doble de capital y el doble de retirada, la duración es la misma.
f: cnmv, ine
=== vivir-de-dividendos-capital-necesario | Vivir de dividendos: cuánto capital haría falta
d: Para cobrar 1.000 euros netos al mes en dividendos hacen falta más de 15.000 brutos al año. Cálculo por tramos, capital según el supuesto y riesgos.
b: Planificación
r: regla-del-4-por-ciento-limitaciones, tributacion-dividendos-irpf-2026, tramos-base-del-ahorro-irpf-2027
Para recibir **12.000 € netos al año** solo en dividendos, necesitarías cobrar unos 15.038 € brutos. Con una rentabilidad por dividendo supuesta del 3 %, eso exige alrededor de 501.000 € invertidos.
## Del neto al bruto
Los dividendos tributan en la base del ahorro. Sobre 15.038 € brutos:
- 6.000 € al 19 %: 1.140 €.
- 9.038 € al 21 %: unos 1.898 €.
- Neto: aproximadamente 12.000 €.
La retención del 19 % no cubre todo, así que habría que ingresar la diferencia en la declaración, unos 181 €. El cálculo supone que no hay otras rentas del ahorro ni retenciones extranjeras.
## Capital según el supuesto
| Rentabilidad por dividendo | Capital para 15.038 € brutos |
|---|---|
| 2 % | 751.900 € |
| 3 % | 501.300 € |
| 4 % | 375.900 € |
| 5 % | 300.800 € |
Un porcentaje alto parece facilitar el objetivo, pero suele esconder más riesgo. La rentabilidad por dividendo se calcula dividiendo el dividendo entre el precio: si la acción se desploma, el porcentaje sube aunque el negocio vaya mal.
## Lo que no está garantizado
Una empresa puede reducir o suspender el dividendo cuando quiera su órgano competente. Si tus ingresos dependen de pocas compañías o de un solo sector, un recorte se nota de inmediato. Además, el dividendo no es dinero extra: al pagarse, sale de la empresa y el precio de la acción tiende a ajustarse en ese importe. Lo relevante es la rentabilidad total, que suma precio y dividendos.
## Dividendos frente a vender una parte
Otra forma de obtener ingresos es vender participaciones. En ese caso solo tributa la ganancia incluida en la venta, mientras que el dividendo tributa entero. Para obtener 12.000 € vendiendo algo en lo que la mitad es ganancia, la base gravada sería mucho menor. A cambio, el número de títulos disminuye y hay que decidir cuándo vender.
## Antes de planteártelo
Cuenta con un colchón que cubra al menos un año de gastos, con la inflación, porque los dividendos pueden no subir al ritmo de los precios, y con los dividendos extranjeros, que pueden sufrir retención en origen. Recuerda que hay deducción por doble imposición, pero con límites, y parte de lo retenido fuera puede requerir reclamarlo en el país de origen.
También pesa el calendario: las empresas no reparten todos los meses, así que necesitarás gestionar la tesorería a lo largo del año.
> Consejo: un objetivo de ingresos se sostiene mejor con varias fuentes que solo con dividendos.
## Comprueba la solidez de cada dividendo
Más que el porcentaje del último año, interesa saber de dónde sale el pago. Algunas preguntas útiles son qué parte del beneficio se reparte, si la empresa se ha endeudado para mantenerlo, si el último importe incluyó un pago extraordinario y cómo se comportó en años difíciles. Un reparto que consume casi todo el beneficio tiene poco margen. También hay fondos que reparten rendimientos, con los que se diversifica más con menos operaciones, aunque sus comisiones reducen lo que llega y el importe distribuido tampoco está garantizado.
? ¿El objetivo es más fácil entre dos personas?
= Algo. Si la cartera pertenece a ambos, cada uno aplica los tramos a su parte, y los primeros 6.000 € de cada base tributan al 19 %.
? ¿Puedo acumular dividendos mientras trabajo?
= Sí, reinvirtiéndolos, pero cada cobro tributa en el año, de modo que solo reinviertes el neto.
f: lirpf, aeat, cnmv
=== aportaciones-crecientes-cada-ano | Aportaciones crecientes: subir tu inversión cada año
d: Cuánto cambia el capital final si subes la aportación mensual un 2 % o un 5 % cada año. Tabla a 20 años partiendo de 200 euros al mes.
b: Interés compuesto
r: interes-compuesto-aportaciones-mensuales-200, empezar-a-invertir-a-los-25-o-35, rentabilidad-real-y-nominal
Empezar con 200 € al mes y **subir la cifra un poco cada año** cambia mucho el resultado. Con un 5 % anual supuesto y 20 años, mantener 200 € fijos lleva a unos 82.200 €; subirlos un 5 % anual, a unos 125.400 €.
## La comparación
| Subida anual de la aportación | Total aportado | Capital a 20 años | Aportación el último año |
|---|---|---|---|
| 0 % | 48.000 € | 82.207 € | 200 € |
| 2 % | 58.314 € | 96.672 € | 291 € |
| 5 % | 79.358 € | 125.426 € | 505 € |
Supuesto: aportación mensual al final de cada mes, capitalización mensual, sin costes ni impuestos, y subida aplicada cada doce meses.
## Qué parte se debe a la subida
Entre la primera y la última fila hay unos 43.200 € de diferencia, pero más de 31.000 € son dinero que has puesto de más. No es magia: subir la aportación sirve sobre todo porque **ahorras más**. El interés compuesto amplifica ese ahorro, especialmente el de los primeros años.
## Cómo decidir el porcentaje
Hay tres criterios habituales:
- Igualar la inflación, para que el esfuerzo real no disminuya.
- Ligarlo al sueldo: cada subida salarial, una parte va a la inversión.
- Fijar una cantidad, por ejemplo 10 € más al mes cada enero.
El 2 % de la tabla equivale a pasar de 200 € a 204 € el segundo año. Apenas se nota. El 5 % acaba exigiendo más del doble al final, y hay que preguntarse si tus ingresos crecerán a ese ritmo y qué otros gastos tendrás, como hijos o una hipoteca.
## Ponerlo en práctica
Muchas transferencias programadas no suben solas. Anota en el calendario una revisión anual y modifica la orden. Hazlo coincidir con el mes en que suele actualizarse tu nómina, de modo que no notes una reducción del dinero disponible.
Si un año no puedes subir, mantén la cifra. Si necesitas bajarla, hazlo sin vender lo acumulado. La constancia suele importar más que acertar con el porcentaje exacto.
Para simularlo en la calculadora, puedes calcular por tramos: el capital final de cinco años se convierte en el inicial de los cinco siguientes, con una aportación más alta. Es una aproximación suficiente para planificar.
Recuerda que el capital de la tabla es nominal y que la ganancia tributará cuando la realices. Para comparar con tu objetivo, traduce la cifra a euros de hoy.
> Truco: destina a la inversión la mitad de cada subida neta de sueldo y disfruta la otra mitad.
## Qué pasa con la inflación
Con un 2 % de inflación supuesta, los 200 € fijos del año veinte compran lo que hoy compran unos 137 €. Es decir, una aportación constante en euros es en realidad una aportación que mengua. La fila del 2 % de la tabla mantiene el mismo esfuerzo en poder de compra durante todo el periodo, y por eso es un buen punto de partida para quien quiere planificar sin exigirse más cada año. Si además tu sueldo crece por encima de los precios, puedes repartir esa mejora entre consumo presente y ahorro. La del 5 % implica un aumento real del esfuerzo, que conviene revisar con honestidad antes de darlo por hecho en tus cálculos.
? ¿Es mejor empezar alto o ir subiendo?
= A igualdad de total aportado, adelantar dinero da más tiempo de capitalización. En la práctica, subir de forma gradual es lo que muchos presupuestos permiten.
? ¿La subida debe ser en enero?
= No. Elige el momento en que te resulte más fácil cumplirla y repítelo cada año.
f: cnmv, bde
=== capitalizacion-mensual-o-anual-interes | Capitalización mensual o anual: cuánto cambia
d: El mismo tipo nominal rinde distinto si se capitaliza cada año, trimestre, mes o día. Tabla a 10 y 30 años y cuándo la diferencia importa.
b: Interés compuesto
r: interes-simple-vs-interes-compuesto, tae-y-tin-al-invertir-diferencias, errores-calculadora-inversion
Cuantas más veces se suman los intereses al capital, más crece el dinero con el mismo tipo nominal. Pero la diferencia es **moderada**: a 10 años, 10.000 € al 5 % nominal pasan de 16.289 € con capitalización anual a 16.470 € con mensual.
## La tabla completa
| Capitalización | A 10 años | A 30 años | Tasa anual equivalente |
|---|---|---|---|
| Anual | 16.289 € | 43.219 € | 5,00 % |
| Trimestral | 16.436 € | 44.402 € | 5,09 % |
| Mensual | 16.470 € | 44.677 € | 5,12 % |
| Diaria | 16.487 € | 44.812 € | 5,13 % |
Pasar de anual a mensual aporta bastante más que pasar de mensual a diaria. A partir de cierta frecuencia, el beneficio adicional casi desaparece.
## La fórmula
Capital final = C × (1 + r / n) elevado a (n × t), donde n es el número de capitalizaciones al año y t los años. La tasa anual equivalente es (1 + r / n) elevado a n, menos 1.
## Por qué dos calculadoras dan resultados distintos
Es una de las causas más comunes. Si una interpreta que el 5 % es nominal con capitalización mensual y otra que es la rentabilidad anual efectiva, la segunda dará menos. Con aportaciones mensuales influye además si el dinero entra al principio o al final de cada mes.
Antes de comparar, comprueba:
- Qué significa exactamente el porcentaje introducido.
- La frecuencia de capitalización.
- El momento de la aportación.
- Si descuenta comisiones, impuestos o inflación.
Para convertir una rentabilidad anual efectiva del 5 % en tipo nominal mensual, se calcula la raíz doceava de 1,05 menos 1 y se multiplica por 12: un 4,89 % aproximadamente.
## En inversiones reales
Un fondo o una acción no capitalizan intereses a fechas fijas. Su precio sube y baja, y la rentabilidad anualizada que se publica ya recoge el efecto compuesto. En esos casos, al simular, conviene pensar en el porcentaje como anual efectivo y saber que la versión mensual de la calculadora será ligeramente más optimista.
La frecuencia importa mucho menos que otras decisiones. A 30 años, pasar de anual a mensual aporta unos 1.458 €, mientras que perder medio punto de rentabilidad por comisiones cuesta varias veces esa cifra.
> Consejo: antes de elegir un producto por abonar intereses cada día, compara su tasa anual y sus condiciones.
## Un ejemplo con un depósito
Supón 20.000 € al 3 % nominal durante un año. Con un único abono al final cobras 600 €. Si los intereses se abonan cada mes y permanecen generando intereses al mismo tipo, serían unos 608 €. Son 8 € de diferencia, antes de impuestos. Pero si cada abono mensual va a tu cuenta corriente y lo gastas, no hay capitalización alguna y el total vuelve a ser 600 €. La frecuencia solo ayuda cuando el interés se queda invertido en las mismas condiciones.
En préstamos ocurre lo mismo visto desde el otro lado: cuando los intereses se suman a la deuda, una capitalización más frecuente la encarece. Por eso la TAE es útil en ambos casos, porque traduce la frecuencia a una cifra anual comparable.
? ¿Qué es la capitalización continua?
= Es el límite teórico al capitalizar sin parar. Para un 5 % equivale a una tasa anual de alrededor del 5,13 %, casi igual que la diaria.
? ¿Los impuestos cambian con la frecuencia?
= Lo que importa es cuándo se cobran o son exigibles los intereses. Si se abonan cada año o cada mes, tributan en ese ejercicio.
f: bde
=== cuanto-tiempo-para-ahorrar-100000-euros | Cuánto se tarda en llegar a 100.000 euros invirtiendo
d: Años necesarios para reunir 100.000 euros aportando 200, 300 o 500 al mes, con supuestos del 0, 3 y 5 %, y qué palanca acorta más el plazo.
b: Objetivos
r: interes-compuesto-aportaciones-mensuales-200, aportaciones-crecientes-cada-ano, objetivo-financiero-cuanto-invertir-mes
Aportando **300 € al mes**, llegarías a 100.000 € en unos 27 años y 10 meses sin rentabilidad, en algo más de 20 años con un 3 % anual y en 17 años y medio con un 5 %. Son supuestos constantes y partiendo de cero.
## Los plazos
| Aportación mensual | 0 % | 3 % | 5 % |
|---|---|---|---|
| 200 € | 41 años y 8 meses | 27 años y 1 mes | 22 años y 7 meses |
| 300 € | 27 años y 10 meses | 20 años y 3 meses | 17 años y 6 meses |
| 500 € | 16 años y 8 meses | 13 años y 7 meses | 12 años y 2 meses |
## Qué palanca pesa más
Con 200 €, pasar del 3 % al 5 % ahorra cuatro años y medio. Con el 3 %, pasar de 200 € a 300 € ahorra casi siete. **La aportación es la variable que controlas**; la rentabilidad, no. Además, cuanto más alta es la aportación, menos depende el plazo del mercado.
## El primer tramo es el más lento
Al principio casi todo el avance se debe a tu dinero. Con 300 € y un 5 %, los primeros 50.000 € requieren alrededor de diez años y medio, y los segundos 50.000 €, unos siete. A medida que el capital crece, los rendimientos hacen una parte mayor del trabajo, y ver el objetivo lejos los primeros años es normal.
## Con un capital inicial
Si ya tienes 10.000 €, el plazo se acorta bastante, porque ese dinero trabaja desde el primer día. Al 5 % supuesto, 10.000 € crecen por sí solos hasta unos 16.500 € en diez años. Prueba en la calculadora con tu saldo actual.
## Descontar inflación e impuestos
Dentro de veinte años, 100.000 € comprarán menos que hoy. Con un 2 % de inflación supuesta, equivaldrían a unos 67.300 € actuales. Si tu meta está pensada en precios de hoy, fija una cifra mayor o calcula con la rentabilidad real.
Y si vendes para gastar el dinero, la ganancia tributará. Con un 5 % y 300 € al mes, unos 63.000 € serían aportaciones y unos 37.000 € ganancia; venderlo todo en un mismo año supondría una cuota de alrededor de 7.650 €. Para disponer de 100.000 € netos habría que acumular más, o repartir la salida en varios ejercicios.
## Si el plazo no te encaja
Tienes cuatro opciones: aportar más, esperar más, rebajar el objetivo o combinar varias. Subir las exigencias de rentabilidad para cuadrar la cuenta es la peor forma de resolverlo, porque aumenta el riesgo de quedarte lejos justo en la fecha que importa.
> Ponte metas intermedias, como 10.000 € y 25.000 €: ayudan a mantener el hábito.
## Acelerar sin forzar
Algunas medidas tienen efecto seguro. Destinar parte de las pagas extra o de una devolución de la renta al objetivo adelanta la fecha sin tocar el presupuesto mensual: 1.000 € adicionales al año equivalen a unos 83 € más cada mes. Revisar comisiones también cuenta, porque un coste anual menor se traduce directamente en rentabilidad. Y subir la cuota cuando termines de pagar un préstamo aprovecha un dinero que ya no contabas como disponible. Anota cada una de estas decisiones y vuelve a simular: verás cuántos meses recorta cada una.
? ¿Y si algún año pierdo dinero?
= El plazo real se alargará o acortará según el comportamiento de cada año. Por eso conviene revisar el plan periódicamente y tener margen.
? ¿Sirve la misma tabla para 50.000 €?
= No dividiendo por dos: con interés compuesto, la mitad del objetivo se alcanza en bastante más de la mitad del tiempo.
f: cnmv, ine
=== cuanto-invertir-al-mes-para-200000-euros | Cuánto invertir al mes para jubilarte con 200.000 €
d: Aportación mensual necesaria para acumular 200.000 euros en 15, 25 o 35 años con supuestos del 2, 4 y 6 %, con ajuste por inflación.
b: Objetivos
r: cuanto-tiempo-para-ahorrar-100000-euros, aportaciones-crecientes-cada-ano, empezar-a-invertir-a-los-25-o-35
Para reunir 200.000 € en 25 años con un 4 % anual supuesto harían falta **unos 389 € al mes**. Si dispones de 35 años bastan unos 219 €; si solo tienes 15, rondan los 813 €.
## La tabla de aportaciones
| Plazo | 2 % | 4 % | 6 % |
|---|---|---|---|
| 15 años | 954 € | 813 € | 688 € |
| 25 años | 514 € | 389 € | 289 € |
| 35 años | 329 € | 219 € | 140 € |
Supuesto: partiendo de cero, aportación al final de cada mes, rentabilidad constante, sin comisiones ni impuestos.
## La fórmula
Aportación = objetivo × i / ((1 + i) elevado a n − 1), siendo i la rentabilidad anual dividida entre 12 y n el número de meses. Si ya tienes un capital, calcula primero en cuánto se convertirá y resta esa cifra del objetivo.
## Fíate menos de la columna optimista
A 35 años, planificar con un 6 % permite aportar 140 €. Si después la rentabilidad fuera del 2 %, con esa cuota acumularías unos 85.000 €, menos de la mitad. Es preferible planificar con un supuesto prudente y recibir una sorpresa positiva que al revés.
## Inflación: la cifra debe crecer
200.000 € dentro de 25 años, con una inflación supuesta del 2 %, equivalen a unos 121.900 € de hoy. Para conservar el poder de compra de 200.000 € actuales harían falta unos 328.000 €. Puedes subir la aportación cada año o calcular directamente con rentabilidad real.
## Qué ingreso permite esa cantidad
Como orden de magnitud, repartir 200.000 € sin rentabilidad en 20 años son unos 833 € al mes antes de impuestos. Es un complemento a la pensión pública, cuya cuantía depende de tu vida laboral y conviene estimar aparte. Conocer ambas cifras permite saber cuánto necesitas de verdad.
## Revisar el plan
Cada uno o dos años, compara el saldo con lo previsto. Si vas por detrás, sube la aportación o retrasa la fecha. A medida que se acerque la jubilación, plantéate cuánto riesgo sigue teniendo sentido, porque una caída fuerte justo antes de empezar a retirar pesa mucho.
Existen vehículos específicos para la jubilación, con ventajas y límites propios. En el plan de pensiones individual, la reducción en el IRPF tiene como tope la menor de 1.500 € al año o el 30 % del rendimiento neto del trabajo y de actividades, y el rescate tributa como rendimiento del trabajo.
> Consejo: empieza con la cuota que puedas sostener y ajusta el objetivo, no al revés.
## Si ya tienes ahorros
Supón que dispones de 30.000 € y faltan 25 años, con el 4 % supuesto. Ese capital, capitalizado cada mes, llegaría por sí solo a unos 81.400 €. Te faltarían unos 118.600 €, y la aportación necesaria bajaría de 389 € a alrededor de 231 € mensuales. Antes de contarlo todo, separa el fondo de emergencia y el dinero comprometido para otros fines: un capital que quizá tengas que usar antes no debería figurar en el plan de jubilación. Las viviendas u otros bienes solo cuentan si de verdad piensas venderlos o sacarles ingresos.
? ¿Incluye la tabla los impuestos de la venta?
= No. La ganancia tributará en la base del ahorro cuando la realices. Retirar poco a poco suele mantenerla en los tramos más bajos.
? ¿Y si aporto una paga extra en vez de cada mes?
= El resultado será parecido, algo distinto según el momento del año en que entre el dinero. Lo decisivo es la suma anual y la constancia.
f: cnmv, lirpf, seg-social
=== sacar-dinero-de-la-inversion-antes-de-tiempo | Sacar dinero de una inversión: cuánto te cuesta
d: Retirar 10.000 euros a mitad del camino resta mucho más al final. Ejemplo a 20 años, impuestos del reembolso y alternativas previas.
b: Interés compuesto
r: fondo-de-emergencia-antes-de-invertir, riesgo-secuencia-de-rentabilidades, interes-compuesto-dinero-crece
Sacar dinero antes de tiempo cuesta más que la cantidad retirada, porque **pierdes también lo que ese dinero habría generado**. Con un 5 % supuesto, retirar 10.000 € diez años antes del final deja unos 16.470 € menos en la meta.
## El ejemplo
Empiezas con 10.000 €, aportas 200 € al mes durante 20 años y supones un 5 % anual con capitalización mensual.
| Escenario | Capital a los 20 años |
|---|---|
| Sin retiradas | 109.333 € |
| Retirada de 10.000 € en el año 10 | 92.863 € |
| Diferencia | 16.470 € |
Cuanto antes sea la retirada, mayor es el coste final, porque quedan más años de capitalización perdida.
## Los impuestos agrandan la brecha
Al reembolsar un fondo o vender acciones tributa la ganancia contenida en lo que sacas. Si de los 10.000 € retirados 3.000 € son ganancia, la cuota al 19 % es de 570 €. Para disponer de 10.000 € limpios tendrías que sacar más de esa cantidad. Además, en los fondos se aplica el criterio de que salen primero las participaciones más antiguas, que suelen acumular más ganancia.
En un plan de pensiones las reglas son distintas: solo puede rescatarse en los supuestos previstos y el importe tributa como rendimiento del trabajo.
## Antes de retirar, revisa
- Si el fondo de emergencia puede cubrir el gasto.
- Si es posible aplazar o fraccionar la compra sin intereses elevados.
- Si basta una retirada menor.
- Si puedes pausar las aportaciones unos meses y destinar ese dinero al gasto.
Pausar tiene un coste mucho menor. Dejar de aportar 200 € durante un año, en el año 10, supone 2.400 € no invertidos, que a diez años vista serían alrededor de 3.850 €.
## Cuándo sí tiene sentido
Si la alternativa es una deuda cara, vender puede ser razonable: los intereses que evitas son seguros y la rentabilidad futura no. También si el objetivo para el que invertías ha llegado, o si ha cambiado tu situación y el dinero ya no debería estar expuesto a oscilaciones.
Si decides reponerlo, calcula cuánto. Para recuperar en los diez años restantes esos 16.470 € tendrías que aportar unos 106 € más al mes con el mismo supuesto.
No confundas tampoco un traspaso entre fondos con una retirada: cuando cumple los requisitos, el dinero sigue invertido y no tributa en ese momento.
> Antes de vender, calcula las dos cifras: lo que te llega hoy neto y lo que dejas de tener en la meta.
## Cómo hacer la cuenta con tus datos
Simula primero el plan completo y anota el capital final. Después calcula en cuánto se convertiría la cantidad que quieres retirar durante los años que faltan, con el mismo supuesto, y resta. Por ejemplo, 3.000 € durante 15 años al 4 % anual serían unos 5.400 €. Ese es el precio aproximado de la retirada en la meta, antes de impuestos. Ponerlo al lado de lo que quieres comprar ayuda a decidir con más calma: a veces compensa claramente, y otras el gasto puede esperar unos meses mientras ahorras aparte.
? ¿Importa de qué inversión saco el dinero?
= Sí. Cambian la ganancia incluida, la retención, las comisiones y el efecto en el reparto de tu cartera. Compara antes de elegir.
? ¿Puedo devolver el dinero sin pagar impuestos?
= En un fondo, volver a invertir no anula la tributación del reembolso anterior. La nueva compra empieza con su propio coste y fecha.
f: lirpf, cnmv
