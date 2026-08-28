import React from 'react'
import { motion, AnimatePresence } from 'framer-motion'

export default function Notifications({items}){
  return (
    <div className="fixed right-4 top-4 z-50 flex flex-col gap-2">
      <AnimatePresence>
        {items.map((it,i)=> (
          <motion.div key={i} initial={{opacity:0, x:50}} animate={{opacity:1, x:0}} exit={{opacity:0, x:50}} className="bg-indigo-600 text-white p-3 rounded shadow">
            <div className="font-semibold">{it.title}</div>
            <div className="text-sm">{it.body}</div>
          </motion.div>
        ))}
      </AnimatePresence>
    </div>
  )
}
