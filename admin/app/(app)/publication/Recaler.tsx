'use client';

import { useState } from 'react';
import { GesteSensible } from '@/components/Geste';
import { dateLongue } from '@/lib/format';

/** Mardi prochain (au moins demain), AAAA-MM-JJ : le jour de reprise proposé par défaut. */
function mardiProchain() {
  const d = new Date();
  d.setUTCDate(d.getUTCDate() + 1);
  while (d.getUTCDay() !== 2) d.setUTCDate(d.getUTCDate() + 1);
  return d.toISOString().slice(0, 10);
}

/**
 * Après un retard (plusieurs posts manqués) : la série repart à ce post, au premier créneau du jour choisi,
 * et tous les suivants glissent d'autant (geste « recaler », `serie recaler`). Reporter un seul post ne suffit pas :
 * il doit rester entre ses voisins, eux aussi passés.
 */
export default function Recaler({ n, titre, prevue, enRetard }: { n: string; titre: string; prevue: string; enRetard: number }) {
  const [le, setLe] = useState(mardiProchain());
  const aujourdHui = new Date().toISOString().slice(0, 10);
  const ok = /^\d{4}-\d{2}-\d{2}$/.test(le) && le >= aujourdHui;
  return (
    <>
      <p style={{ marginTop: 0 }}>
        {enRetard} post{enRetard > 1 ? 's' : ''} en retard, à partir du <b>Nº {n}</b> (prévu {dateLongue(prevue)}). Recaler fait repartir la série à ce post, au premier
        créneau du jour choisi ; tous les suivants glissent d’autant, saisons et bilans compris.
      </p>
      <div className="btns" style={{ alignItems: 'center' }}>
        <input className="entree" style={{ minHeight: 36, padding: '4px 10px', width: 'auto' }} type="date" value={le} min={aujourdHui} onChange={(e) => setLe(e.target.value)} aria-label={`Jour de reprise du Nº ${n}`} />
        <GesteSensible
          geste="recaler"
          cible={n}
          valeur={le}
          classe="btn btn-petit btn-sensible"
          libelle="Recaler la série"
          desactive={!ok}
          recapitulatif={
            <ul className="lignes">
              <li><span className="discret">Reprise</span><span className="fin">Nº {n} · {titre}</span></li>
              <li><span className="discret">Prévu</span><span className="fin">{dateLongue(prevue)}</span></li>
              <li><span className="discret">Repart</span><span className="fin">au premier créneau à partir du {le}</span></li>
              <li><span className="discret">Ensuite</span><span className="fin petit">tous les posts suivants glissent ; rien ne part sur LinkedIn</span></li>
            </ul>
          }
        />
      </div>
      <p className="petit discret" style={{ marginBottom: 0 }}>Le post ne partira à sa nouvelle date que s’il est « relu » (étapes à jour) d’ici là.</p>
    </>
  );
}
