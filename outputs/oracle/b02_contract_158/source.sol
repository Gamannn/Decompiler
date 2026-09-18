pragma solidity ^0.4.25;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Slaughter3D {
    using SafeMath for uint;
    address public owner;
    address public newOwner;
    Snip3DInterface constant Snip3Dcontract_ = Snip3DInterface(0x31cF8B6E8bB6cB16F23889F902be86775bB1d0B3);
    uint256 public toSnipe;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function fetchvault ()  public {

        Snip3Dcontract_.vaultToWallet(address(this));
    }
    function sacUpto (address masternode)  public  {
       require(toSnipe> 0.1 ether);
        toSnipe = toSnipe.sub(0.1 ether);
        Snip3Dcontract_.sendInSoldier.value(0.1 ether)(masternode , 1);
    }
    function unfetchedVault()
        view
        public
        returns(uint256)
    {
        return ( Snip3Dcontract_.myEarnings())  ;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function () external payable{}
    function fetchBalance () onlyOwner public {
      uint256 tosend = address(this).balance.sub(toSnipe);
        msg.sender.transfer(tosend);
    }
    function harvestableBalance()
        view
        public
        returns(uint256)
    {
        uint256 tosend = address(this).balance.sub(toSnipe);
        return ( tosend)  ;
    }
    function sacUp ()  public payable {

        toSnipe = toSnipe.add(msg.value);
    }
}
