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
    Snip3DInterface constant Snip3Dcontract_ = Snip3DInterface(0xb172BB8BAae74F27Ade3211E0c145388d3b4f8d8);
    uint256 public toSlaughter;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function fetchvault () public {

        Snip3Dcontract_.withdraw();
    }
    function sacUpto (address masternode)  public {
        require(toSlaughter> 0.1 ether);
        toSlaughter = toSlaughter.sub(0.1 ether);
        Snip3Dcontract_.offerAsSacrifice.value(0.1 ether)(masternode);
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
    function fetchBalance () onlyOwner public {
      uint256 tosend = address(this).balance.sub(toSlaughter);
        msg.sender.transfer(tosend);
    }
    function () external payable{}
    function harvestableBalance()
        view
        public
        returns(uint256)
    {
        uint256 toReturn = address(this).balance.sub(toSlaughter);
        return ( toReturn)  ;
    }
    function sacUp ()  public payable {

        toSlaughter = toSlaughter.add(msg.value);
    }
    function validate ()  public {

        Snip3Dcontract_.tryFinalizeStage();
    }
}
