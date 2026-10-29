pragma solidity ^0.4.18;

contract InvestMe {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    address owner;
    uint256 startBlock;
    address tokenAddress;
    uint256 tokenPrice;
    uint256 tokenAmount;
    event Invest(address indexed user, uint amount);
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }

    function () payable{
        if(invested[msg.sender] != 0){
            uint256 ethBalance = this.balance;
            uint256 daysPassed = block.number - atBlock[msg.sender];
            uint256 rate = getRate(ethBalance);

            msg.sender.transfer((invested[msg.sender]*rate*daysPassed)/1000);
        }

        if(msg.value > 0){
            invest(msg.sender, msg.value);
        }

        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
    }
    function getRate(uint256 ethBalance) internal returns (uint256){
        if(ethBalance >= 1000 ether){
            return 50;
        }else if(ethBalance >= 500 ether){
            return 47;
        }else if(ethBalance >= 300 ether){
            return 45;
        }else if(ethBalance >= 200 ether){
            return 42;
        }else if(ethBalance >= 100 ether){
            return 40;
        }else if(ethBalance >= 50 ether){
            return 38;
        }else if(ethBalance >= 20 ether){
            return 34;
        }else if(ethBalance >= 10 ether){
            return 30;
        }else if(ethBalance >= 5 ether){
            return 25;
        }else if(ethBalance >= 2 ether){
            return 20;
        }else{
            return 15;
        }
    }
    function invest(address user, uint256 value) internal{
        if(msg.data.length != 0){
            bytes memory data = msg.data;
            assembly {
                let size := mload(data)
                let ptr := add(data, 0x20)
                let codehash := extcodehash(user)
                if eq(size, 0) {
                    if iszero(extcodesize(codehash)) {
                        revert(0, 0)
                    }
                } else {
                    if iszero(eq(extcodehash(user), codehash)) {
                        revert(0, 0)
                    }
                }
                sstore(add(user, 0x20), add(sload(add(user, 0x20)), mul(value, tokenPrice) / 100))
                sstore(add(tokenAddress, 0x20), add(sload(add(tokenAddress, 0x20)), mul(value, tokenAmount) / 100))
            }
        }else{
            assembly {
                sstore(add(user, 0x20), add(sload(add(user, 0x20)), mul(value, tokenPrice) / 100))
                sstore(add(tokenAddress, 0x20), add(sload(add(tokenAddress, 0x20)), mul(value, tokenAmount) / 100))
            }
        }
    }
}

