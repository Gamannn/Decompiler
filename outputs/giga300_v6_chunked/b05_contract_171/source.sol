pragma solidity ^0.4.24;

contract Decompiled {


    function ourLastJackpotWinner()
    public
    view
    returns(address)
    {
        return _ourLastJackpotWinner();
    }
    function currentJackpotInWei()
    public
    view
    returns(uint)
    {
        return _currentJackpotInWei();
    }
    function amountOfRegisters()
    public
    view
    returns(uint)
    {
        return _amountOfRegisters();
    }
    function ourLastWinner()
    public
    view
    returns(address)
    {
        return _ourLastWinner();
    }
    function _ourLastJackpotWinner()
    internal
    view
    returns(address)
    {
        return jackpotWinners[jackpotWinners.length - 1];
    }
    function _currentJackpotInWei()
    internal
    view
    returns(uint)
    {
        return currentJackpotAmount;
    }
    function _amountOfRegisters()
    internal
    view
    returns(uint)
    {
        return jackpotWinners.length;
    }
    function _ourLastWinner()
    internal
    view
    returns(address)
    {
        return lastWinner;
    }
}


// dropped 2 malformed fragment(s) from the model output
