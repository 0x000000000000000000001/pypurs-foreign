module Test.Main where

import Prelude

import Control.Monad.Except (runExcept)
import Data.Array as Array
import Data.Either (Either(..), isLeft)
import Data.Maybe (Maybe(..))
import Effect (Effect)
import Foreign (isNull, isUndefined, readArray, readBoolean, readChar, readInt, readNull, readNumber, readString, tagOf, typeOf, unsafeToForeign)
import Test.Assert (assert, assertEqual)

main :: Effect Unit
main = do
  assertEqual { actual: runExcept (readInt (unsafeToForeign 42)), expected: Right 42 }
  assert (isLeft (runExcept (readInt (unsafeToForeign true))))
  assertEqual { actual: runExcept (readNumber (unsafeToForeign 3.5)), expected: Right 3.5 }
  assert (isLeft (runExcept (readNumber (unsafeToForeign false))))
  assertEqual { actual: runExcept (readString (unsafeToForeign "hello")), expected: Right "hello" }
  assertEqual { actual: runExcept (readBoolean (unsafeToForeign true)), expected: Right true }
  assertEqual { actual: runExcept (readChar (unsafeToForeign 'x')), expected: Right 'x' }
  assertEqual { actual: map Array.length (runExcept (readArray (unsafeToForeign [ 1, 2 ]))), expected: Right 2 }
  assertEqual { actual: typeOf (unsafeToForeign true), expected: "boolean" }
  assertEqual { actual: typeOf (unsafeToForeign 7), expected: "number" }
  assertEqual { actual: tagOf (unsafeToForeign [ 1, 2 ]), expected: "Array" }
  assert (not (isNull (unsafeToForeign 0)))
  assert (not (isUndefined (unsafeToForeign 0)))
  assertEqual { actual: map (map (\_ -> 1)) (runExcept (readNull (unsafeToForeign 5))), expected: Right (Just 1) }
