import React from 'react'
import Image from 'next/image'
import { GraphState } from './playground/Playground'

const Logo = ({ setGraphState }: { setGraphState: (graphState: GraphState | null) => void }) => {
  return (
    <div className='fixed hover:cursor-pointer top-4 left-4 z-50 text-white cursor-pointer mb-4 hover:text-yellow-300 transition-all duration-300 transform hover:scale-105 text-4xl opacity-100' onClick={() => setGraphState(null)}>
     J.A.R.V.I.S. (Just ANOTHER Retrieval Augmented Generation - Very Intelligent System)
    </div>
  )
}

export default Logo
