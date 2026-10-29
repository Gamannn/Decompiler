pragma solidity ^0.4.24;

interface ERC20Interface {
    function totalSupply() external returns (uint);
    function balanceOf(address tokenOwner) external view returns (uint balance);
    function allowance(address tokenOwner, address spender) external returns (uint remaining);
    function transfer(address to, uint tokens) external returns (bool success);
    function approve(address spender, uint tokens) external returns (bool success);
    function transferFrom(address from, address to, uint tokens) external returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {

    if (a == 0) {
      return 0;
    }

    c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    return a / b;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
    c = a + b;
    assert(c >= a);
    return c;
  }
}

contract Decompiled {


    function settings(uint _startBlock, uint _price) public returns(bool){
        require(msg.sender == admin);
        if(msg.sender==admin){
            if(_price > 0){
                startBlock = _startBlock;
                price = _price;
                return true;
            }else{
                price = _price;
                return true;
            }
        }
        return false;
    }
    function withdrawAdmin() public returns(bool){
        require(msg.sender == admin);
        uint ethBalance = ERC20Interface(0xFE417D8EEF16948Ba0301C05f5cBA87e2C1C51C8).balanceOf(this);
        require(ethBalance != 0);
        if(msg.sender == admin){
            ERC20Interface(0xFE417D8EEF16948Ba0301C05f5cBA87e2C1C51C8).transfer(admin, ethBalance);
        }
        if(address(this).balance > 0){
            msg.sender.transfer(address(this).balance);
        }
        return true;
    }
    function price(uint _price) public returns(bool){
        require(msg.sender==admin);
        if(msg.sender==admin){priceSet=_price;return true;}
    }
    function price() public view returns(uint){
        return priceSet;
    }
    function contractbalance() public view returns(uint){
        return address(this).balance;
    }
    function used(address _owner) view public returns (uint) { return balances[_owner]; }
    function () payable public {
        require(price > 0);
        require(msg.value == price);
        require(ERC20Interface(this).transfer(msg.sender, blockReward));
    }
}


// dropped 1 malformed fragment(s) from the model output
