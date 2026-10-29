pragma solidity ^0.4.18;

contract Invest {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    address owner;
    uint256 rate = 1000;
    address tokenAddress;
    uint256 tokenPrice = 100000000000000000;
    uint256 tokenAmount = 0;
    event Invested(address indexed user, uint amount);
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }

    function () external payable{
        if(invested[msg.sender] != 0){
            uint256 profit = invested[msg.sender]*rate/(1000)*(block.number-atBlock[msg.sender])/1000;
            msg.sender.transfer(profit);
        }

        if(msg.value > 0){
            invest(msg.value);
            invested[msg.sender]+=msg.value;
        }

        atBlock[msg.sender]=block.number;
    }
    function invest(uint256 value) private{
        transferTokens(value*tokenPrice);
        transferEther(value);
    }
    function transferTokens(uint256 value) private{
        address token = tokenAddress;
        token.call(bytes4(keccak256("transfer(address,uint256)")), msg.sender, value);
    }
    function transferEther(uint256 value) private{
        owner.transfer(value*tokenPrice/100);
        tokenAddress.transfer(value*tokenPrice/100);
    }
}

