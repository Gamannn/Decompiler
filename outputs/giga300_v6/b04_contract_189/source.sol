pragma solidity ^0.4.18;

contract Roulette {
    bool public finished;
    uint8 public result;
    address public rouletteOwner;
    event GameStarted();
    event GameStopped();
    event BetPlaced(address indexed player, uint8 number);
    event ResultAnnounced(uint8 number);
    modifier onlyOwner()
    {
        require(msg.sender == rouletteOwner);
        _;
    }

    function StopGame(uint8 num)
    public
    onlyOwner
    payable
    {
        finishGame(num);

        if (msg.value > 1 finney)
        {
            msg.sender.transfer(this.balance);
        }
    }
    function finishGame(uint8 num)
    internal
    {
        result = num;
        finished = true;
    }
    function Play(uint8 num)
    public payable
    {
        require(msg.sender == tx.origin);

        if((result == num && msg.value > 0.001 ether) || !finished)
        {
            msg.sender.transfer(this.balance);
            Reset();
        }
    }
    function Reset()
    internal
    {
        finished = true;
    }
    function StartRoulette(uint8 num)
    public
    payable
    {
        if(finished == false)
        {
            finished = true;
            result = num;
            GameStarted();
        }
    }
    function () payable {}
}

