pragma solidity ^0.4.18;

contract Roulette {
    uint8 public result;
    bool public finished;
    address public rouletteOwner;
    uint8 public StartRoulette;
    uint8 public StopGame;
    uint8 public Play;
    event Result(uint8);
    modifier onlyOwner()
    {
        require(msg.sender == rouletteOwner);
        _;
    }

    function () payable {}
}

