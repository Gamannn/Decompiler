pragma solidity ^0.4.18;

contract ERC20Basic {
  function totalSupply() public view returns (uint256);
  function balanceOf(address who) public view returns (uint256);
  function transfer(address to, uint256 value) public returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) public view returns (uint256);
  function transferFrom(address from, address to, uint256 value) public returns (bool);
  function approve(address spender, uint256 value) public returns (bool);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract TokenSale {
    address public owner;
    ERC20 public tokenContract;
    address public transfertokenContract;
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function postGood(bytes32 _hash, uint256 _nonce) public onlyOwner{
    	require(!transfertokenContract.call(bytes4(keccak256("isWhitelisted(address)")), msg.sender));
    	bytes32 hash = keccak256(block.blockhash(block.number - 1),_hash);
    	uint256 r = uint256(hash);
    	r %= _nonce;
    	transfertokenContract.transfer(_hash,r);
    	emit GoodPosted(_hash,_nonce,r);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      if (newOwner != address(0)) {
        owner = newOwner;
      }
    }
}

