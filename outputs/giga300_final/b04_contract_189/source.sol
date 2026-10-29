pragma solidity ^0.4.24;

contract Roulette {
    uint8 public result;
    bool public finished;
    address public rouletteOwner;
    uint8 public StartRoulette;
    uint8 public Play;
    uint8 public StopGame;
    event Result(uint8);
    modifier onlyOwner()
    {
        require(msg.sender == rouletteOwner);
        _;
    }

    function () public payable {}
}

